"""The shared demo account: visitors cannot lock each other out or make it e-mail strangers."""

from __future__ import annotations

import uuid

import pytest
from sqlalchemy import update

from gouvra.core.db import get_sessionmaker
from gouvra.modules.identity.models import User
from gouvra.modules.workspaces.models import Workspace
from tests.helpers import PASSWORD, Outbox, create_workspace, signup

pytestmark = pytest.mark.usefixtures("outbox")


async def _label_demo(user_id: str, workspace_id: str) -> None:
    async with get_sessionmaker()() as db:
        await db.execute(update(User).where(User.id == uuid.UUID(user_id)).values(is_demo=True))
        await db.execute(
            update(Workspace).where(Workspace.id == uuid.UUID(workspace_id)).values(is_demo=True)
        )
        await db.commit()


async def test_demo_account_keeps_its_sign_in_and_other_sessions(
    make_client, outbox: Outbox
) -> None:  # type: ignore[no-untyped-def]
    first = await signup(make_client(), outbox, "demo-visitor@example.com")
    workspace = await create_workspace(first, "Demo")
    await _label_demo(first.user_id, workspace["id"])
    second = make_client()
    login = await second.post(
        "/api/v1/auth/login", json={"email": first.email, "password": PASSWORD}
    )
    assert login.status_code == 200, login.text

    password = await second.post(
        "/api/v1/me/password",
        json={"current_password": PASSWORD, "new_password": "Another-Horse-Battery-43"},
    )
    assert password.status_code == 403
    assert password.json()["code"] == "demo_account"
    email = await second.post(
        "/api/v1/me/email", json={"new_email": "someone-else@example.com", "password": PASSWORD}
    )
    assert email.status_code == 403
    assert email.json()["code"] == "demo_account"

    # Each visitor sees only their own session, and cannot sign the others out.
    own = (await second.get("/api/v1/me/sessions")).json()
    assert [s["current"] for s in own] == [True]
    other = (await first.client.get("/api/v1/me/sessions")).json()
    assert [s["current"] for s in other] == [True]
    assert other[0]["id"] != own[0]["id"]
    revoke_one = await second.delete(f"/api/v1/me/sessions/{other[0]['id']}")
    assert revoke_one.status_code == 403
    revoke_others = await second.post("/api/v1/me/sessions/revoke-others")
    assert revoke_others.status_code == 403
    assert (await first.client.get("/api/v1/me")).status_code == 200

    # Signing yourself out still works.
    assert (await second.delete(f"/api/v1/me/sessions/{own[0]['id']}")).status_code == 204


async def test_demo_workspace_keeps_its_owner_and_sends_no_invitations(
    make_client, outbox: Outbox
) -> None:  # type: ignore[no-untyped-def]
    owner = await signup(make_client(), outbox, "demo-owner@example.com")
    workspace = await create_workspace(owner, "Demo")
    await _label_demo(owner.user_id, workspace["id"])
    base = f"/api/v1/workspaces/{workspace['id']}"

    invited = await owner.client.post(
        f"{base}/invitations", json={"email": "stranger@example.com", "role": "member"}
    )
    assert invited.status_code == 403
    assert invited.json()["code"] == "demo_account"
    assert await outbox.count_to("stranger@example.com") == 0
    deleted = await owner.client.post(f"{base}/delete", json={"confirm_name": "Demo"})
    assert deleted.status_code == 403
    transferred = await owner.client.post(
        f"{base}/transfer-ownership", json={"user_id": owner.user_id}
    )
    assert transferred.status_code == 403
    assert (await owner.client.get(base)).status_code == 200


async def test_other_accounts_still_manage_their_sign_in(make_client, outbox: Outbox) -> None:  # type: ignore[no-untyped-def]
    account = await signup(make_client(), outbox, "regular@example.com")
    changed = await account.client.post(
        "/api/v1/me/password",
        json={"current_password": PASSWORD, "new_password": "Another-Horse-Battery-43"},
    )
    assert changed.status_code == 204, changed.text

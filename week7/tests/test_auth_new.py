"""New tests added in Lab 7 to cover the gaps found in the baseline report."""
from unittest.mock import patch
import auth

# ==========================================
# EXPERIMENT C: Guided Tests (10 Tests)
# ==========================================

# Target: verify_reset_token() valid token returns True
def test_verify_reset_token_accepts_valid_token():
    auth.initialize_store()
    token = auth.generate_reset_token("student@uni.edu")
    assert auth.verify_reset_token(token) is True

# Target: verify_reset_token() unknown token returns False
def test_verify_reset_token_rejects_unknown_token():
    auth.initialize_store()
    assert auth.verify_reset_token("no-such-token") is False

# Target: verify_reset_token() expired token returns False
def test_verify_reset_token_rejects_expired_token():
    auth.initialize_store()
    token = auth.generate_reset_token("student@uni.edu", hours_ago=2)
    assert auth.verify_reset_token(token) is False

# Target: verify_reset_token() used token returns False
def test_verify_reset_token_rejects_used_token():
    auth.initialize_store()
    token = auth.generate_reset_token("student@uni.edu")
    auth.mark_token_used(token)
    assert auth.verify_reset_token(token) is False

# Target: check_lockout() account already locked returns False
def test_check_lockout_blocks_already_locked_account():
    auth.initialize_store()
    auth.lock_account("student@uni.edu")
    assert auth.check_lockout("student@uni.edu", attempt_count=0) is False

# Target: check_lockout() attempt_count below 3 returns True
def test_check_lockout_allows_two_failed_attempts():
    auth.initialize_store()
    assert auth.check_lockout("student@uni.edu", attempt_count=2) is True
    assert auth.is_locked("student@uni.edu") is False

# Target: check_lockout() unknown account with 3 attempts (user is None branch)
def test_check_lockout_blocks_unknown_account_at_three_attempts():
    auth.initialize_store()
    assert auth.check_lockout("nobody@uni.edu", attempt_count=3) is False

# Target: validate_login() email not registered
def test_validate_login_rejects_unregistered_email():
    auth.initialize_store()
    result = auth.validate_login("ghost@uni.edu", "ValidPass1")
    assert result["success"] is False
    assert result["user_id"] is None
    assert result["error"] == "Invalid credentials"

# Target: validate_login() locked account is refused
def test_validate_login_refuses_locked_account():
    auth.initialize_store()
    auth.lock_account("student@uni.edu")
    result = auth.validate_login("student@uni.edu", "ValidPass1")
    assert result["success"] is False
    assert result["error"] == "Account is locked"

# Target: validate_login() third wrong password locks the account
def test_validate_login_locks_account_after_three_wrong_passwords():
    auth.initialize_store()
    for _ in range(3):
        auth.validate_login("student@uni.edu", "WrongPass9")
    assert auth.is_locked("student@uni.edu") is True

# ==========================================
# EXPERIMENT D: Independent Tests (10 Tests)
# ==========================================

# Target: is_session_valid() returns False when no session exists
def test_is_session_valid_no_session():
    auth.initialize_store()
    assert auth.is_session_valid("STU-001") is False

# Target: is_session_valid() returns True for session idle 29 minutes
def test_is_session_valid_idle_29_minutes():
    auth.initialize_store()
    auth.create_session("STU-001", idle_minutes=29)
    assert auth.is_session_valid("STU-001") is True

# Target: is_session_valid() returns False at 30 minutes boundary
def test_is_session_valid_idle_30_minutes_boundary():
    auth.initialize_store()
    auth.create_session("STU-001", idle_minutes=30)
    assert auth.is_session_valid("STU-001") is False

# Target: handle_session() creates new session if none exists
def test_handle_session_creates_new_session():
    auth.initialize_store()
    assert auth.handle_session("STU-001") is True
    assert auth.is_session_valid("STU-001") is True

# Target: handle_session() returns False for expired session
def test_handle_session_expired():
    auth.initialize_store()
    auth.create_session("STU-001", idle_minutes=45)
    assert auth.handle_session("STU-001") is False

# Target: handle_session() refreshes timestamp for valid session
def test_handle_session_refreshes_valid_session():
    auth.initialize_store()
    auth.create_session("STU-001", idle_minutes=25)
    initial_activity = auth.auth_store.sessions["STU-001"]["last_activity"]
    assert auth.handle_session("STU-001") is True
    refreshed_activity = auth.auth_store.sessions["STU-001"]["last_activity"]
    assert refreshed_activity > initial_activity

# Target: send_reset_email() fails for unregistered email
def test_send_reset_email_unregistered():
    auth.initialize_store()
    result = auth.send_reset_email("ghost@uni.edu")
    assert result["sent"] is False
    assert result["error"] == "Email address not found"

# Target: send_reset_email() fails when rate limit is reached
def test_send_reset_email_rate_limit():
    auth.initialize_store()
    for _ in range(3):
        res = auth.send_reset_email("student@uni.edu")
        assert res["sent"] is True
    fourth_res = auth.send_reset_email("student@uni.edu")
    assert fourth_res["sent"] is False
    assert fourth_res["error"] == "Rate limit exceeded"

# Target: send_reset_email() handles token generation exception
def test_send_reset_email_token_generation_failure():
    auth.initialize_store()
    with patch("auth.generate_reset_token", side_effect=Exception("boom")):
        result = auth.send_reset_email("student@uni.edu")
        assert result["sent"] is False
        assert result["error"] == "Token generation failed: boom"

# Target: send_reset_email() handles SMTP delivery exception
def test_send_reset_email_smtp_failure():
    auth.initialize_store()
    with patch("auth._deliver_email", side_effect=ConnectionError("server down")):
        result = auth.send_reset_email("student@uni.edu")
        assert result["sent"] is False
        assert result["error"] == "SMTP error: server down"
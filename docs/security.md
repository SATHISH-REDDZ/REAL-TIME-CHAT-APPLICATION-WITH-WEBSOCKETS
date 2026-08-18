# Platform Security Architecture

## 1. Multi-Layer Security Architecture

```
User → Authentication → Authorization → Input Validation → Business Logic → Database
```

## 2. Password Security & Hashing
- Passwords are never stored in plain text. Werkzeug generates salt-hashed representations using PBKDF2 with SHA256.

## 3. XSS Prevention
- Direct DOM HTML insertion (`innerHTML`) is avoided for user content.
- DOM elements rendering message text use `textContent` or `sanitize_input()` from `app/utils/security.py`.

## 4. Moderation & Audit Logging
- Administrative actions (e.g. `BAN_USER`, `UNBAN_USER`) write immutable records to the `audit_logs` table (`app/models/audit_log.py`).

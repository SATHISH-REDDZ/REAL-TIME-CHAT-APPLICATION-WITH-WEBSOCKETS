# Database Documentation

## Tables & Schema

1. **`users`**:
   - `id` (INT, PK)
   - `username` (VARCHAR, Unique, Indexed)
   - `email` (VARCHAR, Unique, Indexed)
   - `password_hash` (VARCHAR)
   - `bio` (VARCHAR)
   - `status` ('online', 'away', 'dnd', 'offline')
   - `last_seen` (DATETIME)
   - `created_at` (DATETIME)

2. **`rooms`**:
   - `id` (INT, PK)
   - `name` (VARCHAR, Unique, Indexed)
   - `description` (VARCHAR)
   - `room_type` ('public', 'private')
   - `is_private` (BOOLEAN)
   - `created_by` (FK -> users.id)
   - `created_at` (DATETIME)

3. **`room_members`**:
   - `id` (INT, PK)
   - `room_id` (FK -> rooms.id)
   - `user_id` (FK -> users.id)
   - `role` ('member', 'moderator', 'admin')
   - `joined_at` (DATETIME)

4. **`messages`**:
   - `id` (INT, PK)
   - `sender_id` (FK -> users.id, Indexed)
   - `room_id` (FK -> rooms.id, Indexed)
   - `conversation_id` (FK -> conversations.id, Indexed)
   - `content` (TEXT)
   - `is_edited` (BOOLEAN)
   - `is_deleted` (BOOLEAN)
   - `created_at` (DATETIME, Indexed)

5. **`conversations`**:
   - `id` (INT, PK)
   - `user_one_id` (FK -> users.id)
   - `user_two_id` (FK -> users.id)
   - `created_at` (DATETIME)

6. **`notifications`**:
   - `id` (INT, PK)
   - `user_id` (FK -> users.id)
   - `type` (VARCHAR)
   - `message` (TEXT)
   - `is_read` (BOOLEAN)
   - `created_at` (DATETIME)

from app.extensions import db
from app.models.user import User
from app.models.room import Room
from app.models.room_member import RoomMember
from app.models.message import Message

SAMPLE_USERS = [
    ("Sathish", "sathish@example.com", "Python & Full-Stack Lead", "online"),
    ("Rahul", "rahul@example.com", "Frontend UI/UX Specialist", "online"),
    ("Priya", "priya@example.com", "Backend Systems Architect", "away"),
    ("Alex", "alex@example.com", "Cloud Infrastructure Engineer", "dnd"),
    ("Sarah", "sarah@example.com", "Product Designer & Researcher", "online"),
    ("David", "david@example.com", "DevOps & Kubernetes Lead", "offline"),
    ("Emma", "emma@example.com", "Data Scientist & ML Engineer", "online"),
    ("Michael", "michael@example.com", "Mobile App Developer (Flutter)", "away"),
    ("Jessica", "jessica@example.com", "Technical Product Manager", "online"),
    ("Daniel", "daniel@example.com", "QA & Automation Specialist", "offline"),
    ("Sophia", "sophia@example.com", "AI & NLP Specialist", "dnd"),
    ("James", "james@example.com", "Cybersecurity Analyst", "online"),
    ("Olivia", "olivia@example.com", "Full-Stack Web Engineer", "online"),
    ("Benjamin", "benjamin@example.com", "Distributed Systems Architect", "away"),
    ("Ava", "ava@example.com", "Technical Documentation Lead", "offline"),
    ("William", "william@example.com", "Site Reliability Engineer (SRE)", "online"),
    ("Mia", "mia@example.com", "React & Vue Frontend Developer", "online"),
    ("Alexander", "alexander@example.com", "Go & Microservices Developer", "dnd"),
    ("Charlotte", "charlotte@example.com", "Agile Coach & Scrum Master", "online"),
    ("Ethan", "ethan@example.com", "Game Engine Developer (C++)", "away"),
    ("Amelia", "amelia@example.com", "Deep Learning Researcher", "online"),
    ("Henry", "henry@example.com", "PostgreSQL & Database Admin", "offline"),
    ("Harper", "harper@example.com", "Creative & Brand Designer", "online"),
    ("Sebastian", "sebastian@example.com", "Cloud Native Architect", "dnd"),
    ("Evelyn", "evelyn@example.com", "Full-Stack Software Engineer", "online"),
    ("Jack", "jack@example.com", "Linux Systems Administrator", "away"),
    ("Abigail", "abigail@example.com", "iOS Swift Developer", "online"),
    ("Owen", "owen@example.com", "Android Kotlin Specialist", "offline"),
    ("Ella", "ella@example.com", "Security Operations Lead", "online"),
    ("Samuel", "samuel@example.com", "AWS Cloud Specialist", "online"),
    ("Scarlett", "scarlett@example.com", "Senior Frontend Architect", "away"),
    ("Matthew", "matthew@example.com", "REST & GraphQL API Lead", "dnd"),
    ("Grace", "grace@example.com", "Technical Talent Lead", "online"),
    ("Joseph", "joseph@example.com", "Product & Motion Designer", "offline"),
    ("Victoria", "victoria@example.com", "Director of Engineering", "online")
]

def seed_database(app, force=False):
    with app.app_context():
        db.create_all()

        existing_count = User.query.count()
        if existing_count < 30 or force:
            print(f"[Seed] Populating 35 users into database (Current: {existing_count})...")
            
            created_users = []
            for username, email, bio, status in SAMPLE_USERS:
                u = User.query.filter_by(email=email).first()
                if not u:
                    u = User(username=username, email=email, bio=bio, status=status)
                    u.set_password('password123')
                    db.session.add(u)
                else:
                    u.username = username
                    u.bio = bio
                    u.status = status
                created_users.append(u)

            db.session.commit()
            print(f"[Seed] Created/updated {len(created_users)} users (password: password123).")

            # Seed Default Channels & Rooms
            rooms_data = [
                ("General", "General discussion room for all community members", "public", False),
                ("Python", "Python, Flask, and Async WebSockets engineering", "public", False),
                ("Technology", "Latest tech news, frameworks, and innovations", "public", False),
                ("Design", "UI/UX design systems and glassmorphic trends", "public", False),
                ("Artificial-Intelligence", "LLM models, AI agents, and Machine Learning", "public", False),
                ("Announcements", "Official workspace announcements and updates", "public", False),
                ("VIP-Lounge", "Private discussion for core moderators and admins", "private", True)
            ]

            created_rooms = []
            admin_user = User.query.filter_by(username="Sathish").first() or created_users[0]
            for rname, rdesc, rtype, rpriv in rooms_data:
                r = Room.query.filter_by(name=rname).first()
                if not r:
                    r = Room(name=rname, description=rdesc, room_type=rtype, is_private=rpriv, created_by=admin_user.id)
                    db.session.add(r)
                created_rooms.append(r)

            db.session.commit()

            # Add all users to public channels
            all_users = User.query.all()
            for r in created_rooms:
                if not r.is_private:
                    for u in all_users:
                        if not RoomMember.query.filter_by(room_id=r.id, user_id=u.id).first():
                            db.session.add(RoomMember(room_id=r.id, user_id=u.id, role='member'))
            db.session.commit()

            # Add initial sample messages in General
            gen_room = Room.query.filter_by(name='General').first()
            if gen_room and Message.query.filter_by(room_id=gen_room.id).count() < 3:
                u1 = User.query.filter_by(username='Sathish').first()
                u2 = User.query.filter_by(username='Rahul').first()
                u3 = User.query.filter_by(username='Sarah').first()
                
                m1 = Message(sender_id=u1.id, room_id=gen_room.id, content='Welcome everyone to the Enterprise Real-Time Chat Workspace!')
                m2 = Message(sender_id=u2.id, room_id=gen_room.id, content='Hi Sathish! The new glassmorphism interface and WebSocket feed look incredible.')
                m3 = Message(sender_id=u3.id, room_id=gen_room.id, content='Great job team! All 35 active members are connected smoothly.')
                db.session.add_all([m1, m2, m3])
                db.session.commit()

            print(f"[Seed] Database seeding complete with {User.query.count()} users and {Room.query.count()} channels.")
        else:
            print(f"[Seed] Database already contains {existing_count} users. Skipping seed.")


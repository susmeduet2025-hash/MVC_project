import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Workbench-এর user/password বদলালে এখানে (বা DATABASE_URL env দিয়ে) বদলাও
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://mvc_database_tqrn_user:ZEvNXQ53oZ4DIjNNmPCYE6rw8KeFslIT@dpg-dcqec73rjlhs7383l4p0-a.virginia-postgres.render.com/mvc_database_tqrn",
)
# sqlite শুধু test-এর জন্য, তার একটা extra option লাগে
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

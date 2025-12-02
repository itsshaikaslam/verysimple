from sqlalchemy import Column, Integer, String, Text
from .database import Base

class BlogTask(Base):
    __tablename__ = "blog_tasks"

    id = Column(Integer, primary_key=True, index=True)
    input_text = Column(String, index=True)
    output_text = Column(Text, nullable=True)
    status = Column(String, default="PENDING")

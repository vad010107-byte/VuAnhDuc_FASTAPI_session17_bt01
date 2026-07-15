from database import Base
from sqlalchemy import Integer,String,Column,ForeignKey
from sqlalchemy.orm import relationship
class Waybill(Base):
    __tablename__ = "Waybill"
    id = Column(Integer,primary_key=True,index=True)
    tracking_number = Column(String(60))
    shiping_status = Column(String(200))
    package_id = Column(ForeignKey("packages.id"),unique=True)
    package = relationship(
        "Package",
        back_populates="waybill"
    )

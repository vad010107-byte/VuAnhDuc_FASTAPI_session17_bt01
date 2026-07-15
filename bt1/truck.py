from database import Base
from sqlalchemy import Integer,String,Column
from packagetruck import package_truck
from sqlalchemy.orm import relationship

class Package(Base):
    __tablename__ = "truck"
    id = Column(Integer,primary_key=True )
    license_plate = Column(String(50))
    packages = relationship("Package",secondary=package_truck,back_populates="trucks")
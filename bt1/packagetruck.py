from database import Base
from sqlalchemy import Integer,Column,ForeignKey,Table
package_truck = Table(
    "package_truck",
    Base.metadata,

    Column(
        "package_id",
        Integer,
        ForeignKey("packages.id"),
        primary_key=True
    ),

    Column(
        "truck_id",
        Integer,
        ForeignKey("trucks.id"),
        primary_key=True
    )
)
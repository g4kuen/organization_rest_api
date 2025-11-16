from models import Base, Building, Activity, Organization, OrganizationPhone
from app.clients.database import engine, SessionLocal
import random


def seed():
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()

    if session.query(Building).first():
        print("Тестовые данные уже существуют, пропуск.")
        return

    buildings = []
    for i in range(1, 10 + 1):
        b = Building(
            address=f"г. Москва, ул. Примерная {i}, офис {i}",
            latitude=55.7 + i * 0.01,
            longitude=37.6 + i * 0.01
        )
        buildings.append(b)

    session.add_all(buildings)
    session.commit()

    activities = []

    parent_activity = Activity(name="Еда")
    activities.append(parent_activity)

    sub_names = [
        "Молочная продукция", "Мясная продукция", "Овощи",
        "Фрукты", "Хлеб", "Напитки", "Авто",
        "Запчасти", "Сервис"
    ]

    for i, name in enumerate(sub_names, start=1):
        a = Activity(
            name=name,
            parent=parent_activity if i <= 6 else None
        )
        activities.append(a)

    session.add_all(activities)
    session.commit()

    organizations = []
    for i in range(1, 11):
        org = Organization(
            name=f"ООО 'Компания {i}'",
            building_id=random.choice(buildings).id
        )
        organizations.append(org)

    session.add_all(organizations)
    session.commit()

    phones = []
    for org in organizations:
        for _ in range(random.randint(1, 3)):
            phone = OrganizationPhone(
                organization_id=org.id,
                phone_number=f"8-9{random.randint(100_000_000, 999_999_999)}"
            )
            phones.append(phone)

    session.add_all(phones)
    session.commit()

    for org in organizations:
        org.activities = random.sample(activities[1:], k=random.randint(1, 3))

    session.commit()

    print("Тестовые данные успешно добавлены.")


if __name__ == "__main__":
    seed()

from faker import Faker

fake = Faker("en_IN")

cities = [
    "Ahmedabad", "Mumbai", "Delhi", "Bangalore", "Chennai",
    "Pune", "Hyderabad", "Kolkata", "Jaipur", "Surat",
    "Vadodara", "Indore", "Lucknow", "Nagpur", "Bhopal"
]

with open("customers_data.sql", "w") as file:
    for i in range(21, 51):
        first_name = fake.first_name()
        last_name = fake.last_name()
        email = f"{first_name.lower()}.{last_name.lower()}{i}@email.com"
        phone = f"+91-98765{40000 + i}"
        city = fake.random_element(cities)

        sql = f"""
INSERT INTO customers
(first_name, last_name, email, phone, city)
VALUES
('{first_name}', '{last_name}', '{email}', '{phone}', '{city}');
"""
        file.write(sql)

print("customers_data.sql generated successfully!")

from datetime import datetime


class Student:

  def __init__(self, name: str, county: str, dob: str):
    self._name = name
    self._county = county
    self._dob = datetime.strptime(dob, "%Y-%m-%d")

  # Getters
  def get_name(self) -> str:
    return self._name

  def get_county(self) -> str:
    return self._county

  def get_dob(self) -> str:
    return self._dob.strftime("%Y-%m-%d")

  # Setters
  def set_name(self, name: str):
    self._name = name

  def set_county(self, county: str):
    self._county = county

  def set_dob(self, dob: str):
    self._dob = datetime.strptime(dob, "%Y-%m-%d")

  # Method to determine the student's age
  def get_age(self) -> int:
    today = datetime.today()
    age = (
        today.year
        - self._dob.year
        - ((today.month, today.day) < (self._dob.month, self._dob.day))
    )
    return age


# --- Demonstration ---
if __name__ == "__main__":
  # Create a student instance (Date format: YYYY-MM-DD)
  student1 = Student(name="Amina Omondi", county="Nairobi", dob="2005-06-15")

  # Access attributes using getters
  print(f"Name: {student1.get_name()}")
  print(f"County: {student1.get_county()}")
  print(f"Date of Birth: {student1.get_dob()}")
  print(f"Age: {student1.get_age()} years")

  # Update attributes using setters
  student1.set_county("Mombasa")
  print(f"Updated County: {student1.get_county()}")
       
"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "795605fad1d6eddebdc978324270ac19"
GRADE_HASH = "cb8f2a3f6cf9de0da27782b4150b822f26ad9d0eabe5339329d81721a0cfe150"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")

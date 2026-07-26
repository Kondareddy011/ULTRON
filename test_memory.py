# test_memory.py

from brain.memory import *

init_db()

save_memory(
    "Hello",
    "Hi there"
)

print(
    get_memory()
)
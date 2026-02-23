import sys

sys.path.append("./students")
from students import notation, subcription

notation.add_note(1, '15/20')
notation.remove_note(1, '15/20')
subcription.register_student(1, "Milo", "World", "4eme")
subcription.unregister_student(1, "Milo", "World", "4eme")

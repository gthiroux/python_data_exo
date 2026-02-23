import matplotlib.pyplot as plt

fig, ax = plt.subplots()

languages = ["Python", "C", "Java", "C++", "C#", "VB", "JS", "PHP", "Ass."]
counts = [15.33, 14.08, 12.13, 8.01, 5.37, 5.23, 1.83, 1.79, 1.60]


ax.bar(languages, counts, label="blue", color="tab:blue")

ax.set_ylabel("Popularité")
ax.set_xlabel("Langages")
ax.set_title("Popularité des languages de programmation")

plt.show()

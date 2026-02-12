from django.shortcuts import render


def home(request):
    return render(request, "home.html")


# 1️⃣ Timeline photos + textes
def timeline(request):

    return render(request, "timeline.html", {})


# 2️⃣ mini jeu Memory
def memory(request):
    return render(request, "memory.html")


# 3️⃣ Lettre
def letter(request):
    return render(request, "letter.html")


# 4️⃣ Promesses (flip cards)
def future(request):
    promises = [
        "Encore mille voyages ensemble 🌍",
        "Toujours te faire rire même les jours gris ☀️",
        "Te soutenir dans tous tes rêves ✨",
        "Construire notre chez-nous 🏡",
        "T’aimer chaque jour un peu plus ❤️",
    ]
    return render(request, "future.html", {"promises": promises})


# 5️⃣ Quiz
def quiz(request):
    return render(request, "quiz.html")
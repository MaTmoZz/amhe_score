import pygame
import sys
import tkinter as tk
from tkinter import colorchooser
import threading
import time

# Variables globales
minuteur_actif = False
minuteur_reinitialise = True
temps_restant = 4 * 60  # 4 minutes en secondes
minuteur_demarre = False

# Scores initiaux
score_blue = 0
score_red = 0

# Couleurs pour le bouton
color_start = "#00FF00"  # Vert
color_stop = "#FF0000"   # Rouge

# Fonction pour mettre à jour les paramètres
def update_params():
    global team_blue, team_red
    team_blue = entry_blue.get()
    team_red = entry_red.get()

def reset_scores():
    global score_blue, score_red
    score_blue = 0
    score_red = 0
    label_score_blue.config(text=str(score_blue))
    label_score_red.config(text=str(score_red))

def increase_score_blue():
    global score_blue
    score_blue += 1
    label_score_blue.config(text=str(score_blue))

def decrease_score_blue():
    global score_blue
    if score_blue > 0:
        score_blue -= 1
        label_score_blue.config(text=str(score_blue))

def increase_score_red():
    global score_red
    score_red += 1
    label_score_red.config(text=str(score_red))

def decrease_score_red():
    global score_red
    if score_red > 0:
        score_red -= 1
        label_score_red.config(text=str(score_red))

def choose_color_blue():
    global blue
    color_code = colorchooser.askcolor(title="Choisir une couleur pour l'équipe bleue")
    if color_code[0]:
        blue = color_code[0]

def choose_color_red():
    global red
    color_code = colorchooser.askcolor(title="Choisir une couleur pour l'équipe rouge")
    if color_code[0]:
        red = color_code[0]

def toggle_timer():
    global minuteur_demarre
    global minuteur_actif
    if minuteur_demarre:
        # Arrêter le minuteur
        minuteur_actif = False
        toggle_button.config(text="Démarrer le minuteur", bg=color_start)
    else:
        # Démarrer le minuteur
        minuteur_actif = True
        toggle_button.config(text="Arrêter le minuteur", bg=color_stop)
    minuteur_demarre = not minuteur_demarre

def reset_timer():
    global temps_restant, minuteur_reinitialise
    temps_restant = 4 * 60
    minuteur_reinitialise = True

def close_program():
    root.quit()  # Arrête la boucle principale de Tkinter
    pygame.quit()  # Arrête Pygame
    sys.exit()  # Quitte complètement le programme

# Initialiser Tkinter pour les paramètres
root = tk.Tk()
root.title("Paramètres de l'affichage")

# Définir la taille fixe de la fenêtre (par exemple 400x500)
root.geometry("400x500")

# Désactiver le redimensionnement de la fenêtre
root.resizable(False, False)

# Section des noms d'équipes
frame_names = tk.Frame(root)
frame_names.pack(pady=10)

tk.Label(frame_names, text="Nom du combattant bleu:").pack()
entry_blue = tk.Entry(frame_names)
entry_blue.pack()

tk.Label(frame_names, text="Nom du combattant rouge:").pack()
entry_red = tk.Entry(frame_names)
entry_red.pack()

tk.Button(frame_names, text="Mettre à jour", command=update_params).pack(pady=5)

# Section du contrôle des scores pour l'équipe bleue
frame_scores_blue = tk.Frame(root)
frame_scores_blue.pack(pady=10)

tk.Label(frame_scores_blue, text="Score du combattant bleu:").pack()

# Sous-frame pour centrer les boutons et le score
sub_frame_blue = tk.Frame(frame_scores_blue)
sub_frame_blue.pack()

tk.Button(sub_frame_blue, text="-", command=decrease_score_blue).pack(side=tk.LEFT, padx=10)
label_score_blue = tk.Label(sub_frame_blue, text=str(score_blue))
label_score_blue.pack(side=tk.LEFT, padx=10)
tk.Button(sub_frame_blue, text="+", command=increase_score_blue).pack(side=tk.LEFT, padx=10)

# Section du contrôle des scores pour l'équipe rouge
frame_scores_red = tk.Frame(root)
frame_scores_red.pack(pady=10)

tk.Label(frame_scores_red, text="Score du combattant rouge:").pack()

# Sous-frame pour centrer les boutons et le score
sub_frame_red = tk.Frame(frame_scores_red)
sub_frame_red.pack()

tk.Button(sub_frame_red, text="-", command=decrease_score_red).pack(side=tk.LEFT, padx=10)
label_score_red = tk.Label(sub_frame_red, text=str(score_red))
label_score_red.pack(side=tk.LEFT, padx=10)
tk.Button(sub_frame_red, text="+", command=increase_score_red).pack(side=tk.LEFT, padx=10)

# Section de réinitialisation des scores
frame_reset = tk.Frame(root)
frame_reset.pack(pady=20)

tk.Button(frame_reset, text="Réinitialiser les scores", command=reset_scores).pack()

# Section des couleurs des équipes
frame_colors = tk.Frame(root)
frame_colors.pack(pady=10)

tk.Button(frame_colors, text="Choisir couleur bleue", command=choose_color_blue).pack(side=tk.LEFT, padx=10)
tk.Button(frame_colors, text="Choisir couleur rouge", command=choose_color_red).pack(side=tk.LEFT, padx=10)

# Section du contrôle du minuteur
frame_timer = tk.Frame(root)
frame_timer.pack(pady=10)

toggle_button = tk.Button(frame_timer, text="Démarrer le minuteur", command=toggle_timer, bg=color_start)
toggle_button.pack(side=tk.LEFT, padx=10)
tk.Button(frame_timer, text="Réinitialiser le minuteur", command=reset_timer).pack(side=tk.LEFT, padx=10)



# Bouton pour fermer le programme
tk.Button(root, text="Quitter le programme", command=close_program).pack(pady=10)

# Initialiser Pygame
pygame.init()

# Définir les dimensions de la fenêtre en fonction de la taille de l'écran principal
info = pygame.display.Info()
width, height = info.current_w, info.current_h
screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
pygame.display.set_caption("Score en temps réel")

# Couleurs initiales
blue = (0, 0, 255)
red = (255, 0, 0)
white = (255, 255, 255)

# Polices
font = pygame.font.Font(None, 120)
font_score = pygame.font.Font(None, 400)
font_timer = pygame.font.Font(None, 300)

# Noms des équipes
team_blue = "Combattant Bleu"
team_red = "Combattant Rouge"

# Boucle principale Pygame
def run_pygame():
    global score_blue, score_red, team_blue, team_red, blue, red, temps_restant, minuteur_actif, minuteur_reinitialise

    last_update_time = time.time()

    running = True
    while running:
        current_time = time.time()
        dt = current_time - last_update_time
        last_update_time = current_time

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Mise à jour du minuteur
        if minuteur_actif and not minuteur_reinitialise:
            temps_restant -= dt
            if temps_restant <= 0:
                temps_restant = 0
                minuteur_actif = False
                toggle_button.config(text="Démarrer le minuteur", bg=color_start)
                minuteur_demarre = False
        elif minuteur_reinitialise:
            temps_restant = 4 * 60
            minuteur_reinitialise = False

        # Remplir les moitiés de l'écran avec les couleurs respectives
        screen.fill(blue, (0, 0, width // 2, height))
        screen.fill(red, (width // 2, 0, width // 2, height))

        # Rendre les scores sous forme de texte
        text_blue = font_score.render(str(score_blue), True, white)
        text_red = font_score.render(str(score_red), True, white)

        # Rendre les noms des équipes sous forme de texte
        name_blue = font.render(team_blue, True, white)
        name_red = font.render(team_red, True, white)

        # Afficher le temps restant
        minutes, secondes = divmod(int(temps_restant), 60)
        timer_text = font_timer.render(f"{minutes:02}:{secondes:02}", True, white)

        # Positionner les scores, noms et minuteur sur l'écran
        screen.blit(text_blue, (width // 4 - text_blue.get_width() // 2, height // 2 - text_blue.get_height() // 2))
        screen.blit(text_red, (3 * width // 4 - text_red.get_width() // 2, height // 2 - text_red.get_height() // 2))
        screen.blit(name_blue, (width // 4 - name_blue.get_width() // 2, height - 200))
        screen.blit(name_red, (3 * width // 4 - name_red.get_width() // 2, height - 200))
        screen.blit(timer_text, (width // 2 - timer_text.get_width() // 2, 50))

        pygame.display.flip()

    pygame.quit()
    root.quit()

# Lancer Pygame dans un thread séparé
pygame_thread = threading.Thread(target=run_pygame)
pygame_thread.start()

# Lancer la boucle principale de Tkinter
root.mainloop()
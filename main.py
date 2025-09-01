import pygame, sys, random

# ---------- Config ----------
WIDTH, HEIGHT = 800, 520
BG_COLOR = (24, 26, 32)
TEXT_COLOR = (230, 230, 235)
SUBTLE = (180, 185, 195)
BTN_COLOR = (50, 54, 65)
BTN_HOVER = (70, 75, 90)
ACCENT = (120, 170, 255)
CLICK_FLASH_MS = 120
FPS = 60

CHOICES = ["Rock", "Paper", "Scissors"]
KEY_MAP = {pygame.K_r: "Rock", pygame.K_p: "Paper", pygame.K_s: "Scissors"}

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock Paper Scissors")
clock = pygame.time.Clock()

# Fonts
title_font = pygame.font.SysFont("arial", 40, bold=True)
ui_font = pygame.font.SysFont("arial", 26)
small_font = pygame.font.SysFont("arial", 20)
result_font = pygame.font.SysFont("arial", 28, bold=True)

class Button:
    def __init__(self, rect, label):
        self.rect = pygame.Rect(rect)
        self.label = label
        self._txt = ui_font.render(label, True, TEXT_COLOR)
        self._txt_rect = self._txt.get_rect(center=self.rect.center)
        self._flash_until = 0  # timestamp in ms

    def draw(self, surface):
        now = pygame.time.get_ticks()
        hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        base = BTN_HOVER if hovered else BTN_COLOR
        color = ACCENT if now < self._flash_until else base
        pygame.draw.rect(surface, color, self.rect, border_radius=12)
        pygame.draw.rect(surface, ACCENT, self.rect, width=2, border_radius=12)
        surface.blit(self._txt, self._txt_rect)

    def clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)

    def flash(self):
        self._flash_until = pygame.time.get_ticks() + CLICK_FLASH_MS


# ---- Layout: choice buttons ----
gap = 20
btn_w, btn_h = 180, 70
total_w = 3 * btn_w + 2 * gap
start_x = (WIDTH - total_w) // 2
y = HEIGHT - btn_h - 70

choice_buttons = [
    Button((start_x + i * (btn_w + gap), y, btn_w, btn_h), CHOICES[i])
    for i in range(3)
]
label_to_button = {b.label: b for b in choice_buttons}

# ---- Layout: utility buttons (Reset / Exit) ----
util_w, util_h = 140, 48
util_y = y + btn_h + 12
reset_btn = Button((start_x, util_y, util_w, util_h), "Reset")
exit_btn = Button((start_x + util_w + 12, util_y, util_w, util_h), "Exit")

# ---- State ----
player_choice = None
computer_choice = None
result = None       # "Win" | "Lose" | "Tie" | None
result_msg = ""     # friendly text like "Rock beats Scissors — You Win!"


# ---------- Game Logic (Phase 2) ----------
def determine_winner(player: str, computer: str):
    """Return (outcome, message) where outcome in {'Win','Lose','Tie'}."""
    if player == computer:
        return "Tie", f"Both chose {player} — It's a tie."

    rules = {
        "Rock": "Scissors",     # Rock beats Scissors
        "Paper": "Rock",        # Paper beats Rock
        "Scissors": "Paper"     # Scissors beats Paper
    }
    if rules[player] == computer:
        return "Win", f"{player} beats {computer} — You Win!"
    else:
        return "Lose", f"{computer} beats {player} — You Lose."


def computer_pick():
    return random.choice(CHOICES)


def handle_player_pick(choice: str):
    global player_choice, computer_choice, result, result_msg
    player_choice = choice
    computer_choice = computer_pick()
    result, result_msg = determine_winner(player_choice, computer_choice)
    # UI feedback flash
    if choice in label_to_button:
        label_to_button[choice].flash()


def reset_game():
    """Clear selections and result (also bound to 'N' key and Reset button)."""
    global player_choice, computer_choice, result, result_msg
    player_choice = None
    computer_choice = None
    result = None
    result_msg = ""


def exit_game():
    """Exit application cleanly (also bound to Esc and Q)."""
    pygame.quit()
    sys.exit()


# ---------- Drawing ----------
def draw_header():
    title = title_font.render("Rock  Paper  Scissors", True, TEXT_COLOR)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 50)))
    hint = small_font.render(
        "Click a button or press R / P / S.  (N = Reset, Esc/Q = Exit)",
        True, SUBTLE
    )
    screen.blit(hint, hint.get_rect(center=(WIDTH // 2, 85)))


def draw_selections():
    left_label = small_font.render("You picked:", True, (200, 205, 215))
    right_label = small_font.render("Computer picked:", True, (200, 205, 215))
    screen.blit(left_label, (120, 140))
    screen.blit(right_label, (WIDTH - 120 - right_label.get_width(), 140))

    ptxt = ui_font.render(player_choice if player_choice else "—", True, TEXT_COLOR)
    ctxt = ui_font.render(computer_choice if computer_choice else "—", True, TEXT_COLOR)

    pygame.draw.rect(screen, BTN_COLOR, (100, 170, 220, 80), border_radius=10)
    pygame.draw.rect(screen, ACCENT, (100, 170, 220, 80), width=2, border_radius=10)
    screen.blit(ptxt, ptxt.get_rect(center=(210, 210)))

    pygame.draw.rect(screen, BTN_COLOR, (WIDTH - 320, 170, 220, 80), border_radius=10)
    pygame.draw.rect(screen, ACCENT, (WIDTH - 320, 170, 220, 80), width=2, border_radius=10)
    screen.blit(ctxt, ctxt.get_rect(center=(WIDTH - 210, 210)))


def draw_result():
    # Panel for the outcome
    pygame.draw.rect(screen, BTN_COLOR, (140, 270, WIDTH - 280, 80), border_radius=12)
    pygame.draw.rect(screen, ACCENT, (140, 270, WIDTH - 280, 80), width=2, border_radius=12)

    if result is None:
        txt = result_font.render("Make a choice to see the result.", True, SUBTLE)
    else:
        color = TEXT_COLOR
        if result == "Win":
            color = (120, 230, 160)
        elif result == "Lose":
            color = (240, 120, 120)
        txt = result_font.render(result_msg, True, color)
    screen.blit(txt, txt.get_rect(center=(WIDTH // 2, 310)))


def draw_buttons():
    for btn in choice_buttons:
        btn.draw(screen)
    # Utility buttons
    reset_btn.draw(screen)
    exit_btn.draw(screen)


# ---------- Main Loop ----------
def main():
    reset_game()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game()

            if event.type == pygame.KEYDOWN:
                if event.key in KEY_MAP:
                    handle_player_pick(KEY_MAP[event.key])
                elif event.key == pygame.K_n:
                    reset_game()
                elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                    exit_game()

            # Mouse clicks
            for btn in choice_buttons:
                if btn.clicked(event):
                    handle_player_pick(btn.label)

            if reset_btn.clicked(event):
                reset_game()
                reset_btn.flash()

            if exit_btn.clicked(event):
                exit_btn.flash()
                exit_game()

        screen.fill(BG_COLOR)
        draw_header()
        draw_selections()
        draw_result()
        draw_buttons()

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()

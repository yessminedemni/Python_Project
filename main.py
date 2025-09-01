import pygame, sys, random

WIDTH, HEIGHT = 800, 500
BG_COLOR = (24, 26, 32)
TEXT_COLOR = (230, 230, 235)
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

title_font = pygame.font.SysFont("arial", 40, bold=True)
ui_font = pygame.font.SysFont("arial", 26)
small_font = pygame.font.SysFont("arial", 20)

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
        # brief flash after click
        color = ACCENT if now < self._flash_until else base
        pygame.draw.rect(surface, color, self.rect, border_radius=12)
        pygame.draw.rect(surface, ACCENT, self.rect, width=2, border_radius=12)
        surface.blit(self._txt, self._txt_rect)

    def clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)

    def flash(self):
        self._flash_until = pygame.time.get_ticks() + CLICK_FLASH_MS

gap = 20
btn_w, btn_h = 180, 70
total_w = 3 * btn_w + 2 * gap
start_x = (WIDTH - total_w) // 2
y = HEIGHT - btn_h - 40

buttons = [
    Button((start_x + i * (btn_w + gap), y, btn_w, btn_h), CHOICES[i])
    for i in range(3)
]
label_to_button = {b.label: b for b in buttons}

player_choice = None
computer_choice = None

def computer_pick():
    return random.choice(CHOICES)

def handle_player_pick(choice):
    global player_choice, computer_choice
    player_choice = choice
    computer_choice = computer_pick()
    # UI feedback
    if choice in label_to_button:
        label_to_button[choice].flash()

def draw_header():
    title = title_font.render("Rock  Paper  Scissors", True, TEXT_COLOR)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 60)))
    hint = small_font.render(
        "Click a button or press R / P / S. ",
        True, (180, 185, 195)
    )
    screen.blit(hint, hint.get_rect(center=(WIDTH // 2, 100)))

def draw_selections():
    left_label = small_font.render("You picked:", True, (200, 205, 215))
    right_label = small_font.render("Computer picked:", True, (200, 205, 215))
    screen.blit(left_label, (120, 170))
    screen.blit(right_label, (WIDTH - 120 - right_label.get_width(), 170))

    ptxt = ui_font.render(player_choice if player_choice else "—", True, TEXT_COLOR)
    ctxt = ui_font.render(computer_choice if computer_choice else "—", True, TEXT_COLOR)

    pygame.draw.rect(screen, BTN_COLOR, (100, 200, 220, 80), border_radius=10)
    pygame.draw.rect(screen, ACCENT, (100, 200, 220, 80), width=2, border_radius=10)
    screen.blit(ptxt, ptxt.get_rect(center=(210, 240)))

    pygame.draw.rect(screen, BTN_COLOR, (WIDTH - 320, 200, 220, 80), border_radius=10)
    pygame.draw.rect(screen, ACCENT, (WIDTH - 320, 200, 220, 80), width=2, border_radius=10)
    screen.blit(ctxt, ctxt.get_rect(center=(WIDTH - 210, 240)))

def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key in KEY_MAP:
                handle_player_pick(KEY_MAP[event.key])
            for btn in buttons:
                if btn.clicked(event):
                    handle_player_pick(btn.label)

        screen.fill(BG_COLOR)
        draw_header()
        draw_selections()
        for btn in buttons:
            btn.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()

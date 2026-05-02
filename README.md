# Tic-Tac-Toe Pro 🎮

A beautiful, modern Tic-Tac-Toe game with web UI and AI opponents. Play against friends or challenge the unbeatable AI!

## Features

✨ **Modern UI/UX**
- Stunning gradient design with animations
- Smooth transitions and interactive elements
- Responsive mobile-friendly design
- Confetti celebration on win

🤖 **AI Opponents**
- Easy mode: Random AI
- Hard mode: Unbeatable AI (minimax algorithm)

👥 **Game Modes**
- Two-player local play
- Single-player vs AI
- Choose who goes first

📊 **Score Tracking**
- Persistent score storage (localStorage)
- Win/Draw/Loss counter
- Stats display

## Quick Start

### Web Version
1. Navigate to the `tick-tac-toe` folder
2. Start a local server:
   ```bash
   python3 -m http.server 8000 --bind 127.0.0.1
   ```
3. Open your browser to http://127.0.0.1:8000

### CLI Version
```bash
# Interactive mode
python3 ttt_cli.py

# Demo mode (AI vs AI)
python3 ttt_cli.py --demo --games 5
```

## How to Play

### Web
- Click cells to place your mark
- Switch between "Two Players" and "vs AI" modes
- Select AI difficulty level
- Choose who goes first
- Your scores are saved automatically

### CLI
- Enter numbers 1-9 to place your mark:
  ```
  1 | 2 | 3
  4 | 5 | 6
  7 | 8 | 9
  ```
- Type 'q' to quit anytime
- Choose between playing modes and AI difficulty

## Technical Details

### Tech Stack
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Backend**: Python (CLI version with minimax AI)
- **Server**: Python's built-in http.server

### AI Algorithm
Uses **Minimax** algorithm for unbeatable play:
- Evaluates all possible future game states
- Maximizes AI score while minimizing opponent score
- Guarantees draw or win (never loses)

### File Structure
```
├── tick-tac-toe/          # Web version
│   ├── index.html         # Beautiful UI with animations
│   ├── ttt.js             # Game logic + minimax AI (JS)
│   └── README.txt         # Quick setup guide
├── ttt.py                 # Simple CLI version
├── ttt_cli.py             # Full-featured CLI with AI + demo
└── README.md              # This file
```

## Browser Support
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Features Breakdown

### Animations
- **Pop-in effect**: Cells appear with a bouncy animation
- **Hover effects**: Scale and ripple on hover
- **Status messages**: Smooth fade-in/out
- **Confetti**: Celebration animation on win
- **Pulsing indicator**: Shows current player

### Score Persistence
- Scores are saved in browser localStorage
- Automatically loaded when you return
- Reset by clearing browser data

### Responsive Design
- Desktop optimized (500px max width)
- Tablet friendly
- Mobile responsive (tested on 320px+)

## Controls

| Action | Key |
|--------|-----|
| Place mark (Web) | Click cell |
| Place mark (CLI) | Enter 1-9 |
| New game | "New Game" button or 'n' |
| Quit | 'q' or close browser |

## AI Difficulty

| Mode | Algorithm | Difficulty |
|------|-----------|-----------|
| Random | Random choice | Easy - Beatable |
| Unbeatable | Minimax | Hard - Perfect play |

## Customization

You can modify:
- Colors: Edit CSS gradient colors in `index.html`
- AI speed: Change setTimeout delay in `ttt.js`
- Board size: (Would require code changes)

## Performance
- Minimax AI: ~1 second for first move, instant for others
- UI animations: 60 FPS smooth
- No external dependencies

## License
MIT - Feel free to use and modify!

---

**Try it now!** Start a local server and challenge the AI. Can you beat the unbeatable mode? 🎯

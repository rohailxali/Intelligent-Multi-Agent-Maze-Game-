# VIVA CHEAT SHEET - Visual Guide & Quick Reference

---

## 🎮 GAME AT A GLANCE

```
┌─────────────────────────────────────────────┐
│         INTELLIGENT MAZE GAME               │
├─────────────────────────────────────────────┤
│  21×21 Maze                                 │
│  ┌──────────────────────────────────────┐   │
│  │ P = Human Player                     │   │
│  │ A = AI Player                        │   │
│  │ M = Monster                          │   │
│  │ C = Coins (12 total)                 │   │
│  │ E = Exits (unlocked at turn 15)      │   │
│  │ ░ = Walls                            │   │
│  └──────────────────────────────────────┘   │
└─────────────────────────────────────────────┘

SCORING:
• Coin = +15 points
• Exit = +50 points
• Caught by monster = -∞ (game over)
```

---

## 🤖 THREE AI ALGORITHMS SUMMARY

### 1️⃣ MINIMAX + ALPHA-BETA (AI Player)
```
PURPOSE: Make smart game decisions
HOW: Look 4 moves ahead, pick best move
SPEED: ~20-50ms per decision
INNOVATION: Alpha-Beta Pruning (40-60% faster)

VISUAL:
        AI Move
        /  |  \
      Opt1 Opt2 Opt3
      / \  / \  / \
     ...  ✂️ ...    ← Pruned branches!
    (skip evaluating these)
```

**Remember**: Minimax assumes opponent plays optimally

---

### 2️⃣ A* PATHFINDING (Monster)
```
PURPOSE: Find shortest path to chase player
HOW: f = g + h (actual cost + estimated cost)
HEURISTIC: Manhattan distance
SPEED: 30-40% faster than UCS

EXAMPLE:
From (5,5) to (8,10):
Distance = |5-8| + |5-10| = 3 + 5 = 8 steps

COMPARISON:
UCS:  Explores all directions equally ← Slow
A*:   Focuses on promising directions ← Fast ✓
```

**Remember**: A* with admissible heuristic = optimal solution

---

### 3️⃣ CSP + BACKTRACKING (Coin Placement)
```
PURPOSE: Fair, strategic coin placement
HOW: Try → Check Constraints → Backtrack if fail
CONSTRAINTS: 5 rules must be satisfied
RESULT: 0 violations, fair distribution

VISUAL:
Try Position 1 ✓ OK? → Place Coin → Try Position 2
Try Position 3 ✗ Too close? → Backtrack → Try Position 4
                 ↑
          Forward Checking
       (remove impossible options early)
```

**Remember**: CSP ensures game fairness and balance

---

## 📊 THREE MAZE ALGORITHMS

```
┌─────────────────────────────────────────┐
│ ALGORITHM COMPARISON                    │
├──────────┬──────────────┬─────────────┤
│          │ How It Works  │ Result      │
├──────────┼──────────────┼─────────────┤
│ DFS      │ Go deep      │ Long paths  │
│ BFS      │ Go wide      │ Balanced    │
│ Prim's   │ Connect      │ Balanced ✓  │ ← CHOSEN
│          │ regions      │             │
└──────────┴──────────────┴─────────────┘
```

---

## 🏗️ ARCHITECTURE DIAGRAM

```
┌──────────────────────────────────────────────────┐
│                   MAIN.PY                        │
│         (Game Loop & Orchestration)              │
└──────┬───────────────────────────────┬───────────┘
       │                               │
   ┌───▼─────┐  ┌──────────┐  ┌───────▼──┐
   │ AI       │  │ Monster  │  │ Human    │
   │ Player   │  │ Agent    │  │ Input    │
   │ (Minimax)│  │(A-Star)  │  │(Keyboard)│
   └───┬─────┘  └────┬─────┘  └───┬──────┘
       │             │             │
       └─────────────┼─────────────┘
                     │
          ┌──────────▼──────────┐
          │   GAME_STATE.PY     │
          │ (Core Data Storage) │
          │ ┌─────────────────┐ │
          │ │ Positions       │ │
          │ │ Scores          │ │
          │ │ Coins           │ │
          │ │ Maze            │ │
          │ │ Exits           │ │
          │ └─────────────────┘ │
          └─────────┬──────────┘
                     │
    ┌────────────────┼────────────────┐
    │                │                │
┌───▼──────┐   ┌────▼─────┐  ┌──────▼───┐
│RENDERER  │   │METRICS    │  │CSP_MODULE│
│(Display) │   │(Logging)  │  │(CSP)     │
└──────────┘   └───────────┘  └──────────┘
```

---

## ⚙️ CONFIGURATION IMPACT

```
┌─────────────────────────────────────────┐
│ MODIFY config.py TO CHANGE DIFFICULTY   │
├─────────────────────────────────────────┤
│                                         │
│ MINIMAX_DEPTH = 4  (default)            │
│ • Increase → AI thinks deeper → Harder  │
│ • Decrease → AI thinks less → Easier    │
│                                         │
│ WEIGHT_MONSTER_PENALTY = 100            │
│ • Increase → AI avoids monster → Easier │
│ • Decrease → AI takes risks → Harder    │
│                                         │
│ COIN_COUNT = 12                         │
│ • Increase → More to collect → Longer   │
│ • Decrease → Fewer coins → Shorter      │
│                                         │
│ EXIT_UNLOCK_TURN = 15                   │
│ • Increase → More time for coins → Hard │
│ • Decrease → Faster exit unlock → Easy  │
│                                         │
└─────────────────────────────────────────┘
```

---

## 📈 EXPERIMENT RESULTS SUMMARY

### Experiment 1: Minimax Depth
```
Depth 2:  ░░░░░ nodes    ██ time
Depth 3:  ░░░░░░░░░░ nodes   ███ time  
Depth 4:  ░░░░░░ nodes (Pruning!)  ██░ time

Result: Alpha-Beta Pruning is EFFECTIVE ✓
Deeper searches with pruning = fewer nodes!
```

### Experiment 2: A* vs UCS
```
UCS:    ██████████ nodes   ███ time
A*:     ███████ nodes      ██░ time

Result: A* is 30-40% more efficient! ✓
Heuristic focus = fewer nodes explored
```

### Experiment 3: CSP vs Random
```
CSP:     0 violations ✓  Fair distribution ✓
Random:  3-4 violations  Unfair clustering ✗

Result: CSP significantly better! ✓
Constraints = balanced gameplay
```

---

## 🔄 GAME LOOP SEQUENCE

```
START
  │
  ├─→ Generate Maze (Prim's algorithm)
  │
  ├─→ Place Coins (CSP with constraints)
  │
  ├─→ Initialize all agents (positions, scores)
  │
  └─→ GAME LOOP:
      │
      ├─1. Human Player Moves (keyboard)
      │
      ├─2. AI Decides (Minimax depth 4)
      │    ├─ Evaluate all legal moves
      │    ├─ Use Alpha-Beta pruning
      │    └─ Return best move + evaluation
      │
      ├─3. Monster Chases (A* pathfinding)
      │    ├─ Target = higher-scoring player
      │    ├─ Find path using Manhattan heuristic
      │    └─ Move one step closer
      │
      ├─4. Update Game State
      │    ├─ Check coin collisions
      │    ├─ Check monster collisions
      │    ├─ Unlock exits if turn ≥ 15
      │    └─ Update scores
      │
      ├─5. Render Board (Tkinter + PIL)
      │
      ├─6. Log Metrics (JSON)
      │
      └─7. Check Win Condition
         └─ If not won: repeat loop
            If won: show winner & END
```

---

## 💡 KEY CONCEPTS AT A GLANCE

```
╔════════════════════════════════════════════════════════╗
║ CONCEPT           │ WHAT               │ WHY NEEDED    ║
╠════════════════════════════════════════════════════════╣
║ Minimax           │ Game tree search   │ Smart AI      ║
║ Alpha-Beta        │ Pruning            │ Speed         ║
║ A*                │ Pathfinding        │ Fast monster  ║
║ Heuristic         │ Manhattan distance │ A* guidance   ║
║ CSP               │ Constraint solver  │ Fair coins    ║
║ Backtracking      │ Try & undo         │ CSP solving   ║
║ Immutable State   │ Copy, don't modify │ Safety        ║
║ Game Tree         │ Decision branches  │ Evaluation    ║
║ Admissible        │ Never overestimate │ Optimality    ║
║ Forward Checking  │ Early pruning      │ Efficiency    ║
╚════════════════════════════════════════════════════════╝
```

---

## 📝 ANSWER STRUCTURE TEMPLATE

**For ANY question, use this structure:**

```
Q: [Question]

A: 
1. SIMPLE ANSWER (1-2 sentences)
   "It's basically..."

2. TECHNICAL EXPLANATION (2-3 sentences)
   "More specifically, it works by..."

3. CONCRETE EXAMPLE
   "For instance, when..."

4. CONNECTION
   "This relates to the project because..."

5. OPTIONAL MATH/CODE
   "Here's how it's implemented:
    f = g + h"
```

---

## 🎯 NUMBERS TO MEMORIZE

```
Maze Size:           21 × 21 cells
Coin Count:          12 coins
Exit Unlock:         Turn 15
AI Depth:            4 moves
Coin Points:         15 points
Exit Points:         50 points
Pruning Speedup:     40-60%
A* Efficiency:       30-40% fewer nodes
A* Speed:            2-3x faster than UCS
CSP Violations:      0 (CSP) vs 3-4 (random)
Decision Time:       20-50 milliseconds
Maze Algorithms:     DFS, BFS, Prim's
AI Algorithms:       Minimax, A*, CSP
Tech Stack:          Python, Tkinter, PIL
```

---

## ⚡ QUICK PROBLEM-SOLVING GUIDE

**Q: "Why is the AI slow?"**
→ Increase Alpha-Beta pruning intensity OR reduce MINIMAX_DEPTH

**Q: "Why is the AI dumb?"**
→ Increase MINIMAX_DEPTH OR improve evaluation function weights

**Q: "Why are coins unfairly placed?"**
→ Check CSP constraints - they might be too strict

**Q: "Why is the monster slow?"**
→ A* shouldn't be slow - it's already optimized. Check for bugs.

**Q: "Why do games feel unbalanced?"**
→ Adjust WEIGHT_MONSTER_PENALTY and WEIGHT_COIN in config.py

**Q: "Why can't the AI find a path?"**
→ Check if monster's position is valid (not in a wall)

---

## 🏆 TALKING POINTS (MEMORIZE THESE!)

1. **"Three algorithms in one"**
   → Minimax (decisions) + A* (pathfinding) + CSP (placement)

2. **"Alpha-Beta cuts computation in half"**
   → 40-60% faster while finding the same solution

3. **"A* with admissible heuristic guarantees optimal path"**
   → Manhattan distance never overestimates grid distance

4. **"CSP makes the game fair"**
   → Satisfies all constraints, beats random placement

5. **"Immutable state pattern prevents interference"**
   → Each agent works with a copy, original stays safe

---

## ❌ COMMON MISTAKES TO AVOID

```
❌ Don't say: "The AI is perfect"
✓ Say: "The AI plays optimally within depth 4"

❌ Don't say: "A* explores fewer nodes randomly"
✓ Say: "A* explores fewer nodes by using Manhattan distance heuristic"

❌ Don't say: "CSP is slow"
✓ Say: "CSP is efficient with forward checking"

❌ Don't say: "Alpha-Beta never prunes"
✓ Say: "Alpha-Beta prunes branches that won't affect the decision"

❌ Don't say: "The monster is random"
✓ Say: "The monster uses A* to find optimal paths deterministically"
```

---

## 🎤 VIVA DAY CHECKLIST

Before you go into the viva:

- [ ] Review the 3 main algorithms (Minimax, A*, CSP)
- [ ] Remember the 5 CSP constraints
- [ ] Know the 3 maze algorithms
- [ ] Memorize the numbers (21×21, 12 coins, depth 4)
- [ ] Practice explaining Minimax in 30 seconds
- [ ] Practice explaining A* in 30 seconds
- [ ] Practice explaining CSP in 30 seconds
- [ ] Think of real examples from your code
- [ ] Prepare to show code if needed
- [ ] Be ready to draw diagrams
- [ ] Have confident body language!

---

## 🌟 FINAL WISDOM

```
"A viva is not an interrogation.
It's a conversation where the examiner 
learns from YOU, the expert on your project."

Remember:
✓ You built it
✓ You understand it best
✓ You can explain it clearly
✓ You're prepared!

Be confident. You've got this! 🍀
```

---

*Last Updated: June 2, 2026 | Good Luck! 🎓*

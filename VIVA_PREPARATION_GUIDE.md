# VIVA PREPARATION GUIDE - Intelligent Multi-Agent Maze Game

---

## 📌 PROJECT OVERVIEW

### **What is your project?**
Your project is an **Intelligent Multi-Agent Maze Game** where:
- A human player navigates a maze trying to collect coins and reach exits
- An AI player (controlled by your computer) does the same thing
- A monster chases both players, trying to catch whoever has more points
- The game uses advanced AI algorithms to make intelligent decisions

### **Why did you make this?**
This is a **semester project for AI Lab** that demonstrates key AI concepts:
- How computers can make smart decisions (game-playing AI)
- How computers can find the shortest path (pathfinding)
- How to solve constraint problems (placing coins fairly)
- How to generate random mazes procedurally

---

## 🎮 GAME MECHANICS (Simple Explanation)

### **Game Setup**
1. A **21×21 maze** is randomly generated using algorithms
2. **Three characters** start at different positions:
   - Human player (you control with arrow keys)
   - AI player (computer controlled)
   - Monster (the enemy)
3. **12 coins** are placed strategically around the maze
4. **2 exit doors** are placed but locked initially

### **Game Rules**
- Players collect coins to earn points (1 coin = 15 points)
- After **15 turns**, exits unlock (50 points if you exit)
- Monster appears and chases the player with **higher score**
- Game ends when someone reaches an exit or gets caught
- All three agents move each turn

### **Turn Order**
Each turn, agents move in this order:
1. Human player moves (if playing)
2. AI player makes a decision
3. Monster chases the leading player

---

## 🤖 AI ALGORITHMS USED

### **1. MINIMAX WITH ALPHA-BETA PRUNING (AI Player Decision-Making)**

**What is it?**
- Minimax is a game-playing algorithm that thinks multiple steps ahead
- It assumes both players play optimally (human tries to win, monster tries to catch)
- Looks ahead 4 moves into the future

**How does it work? (Simple Analogy)**
- Imagine chess: "If I move here, what will the opponent do? If they do that, what will I do next?"
- The AI evaluates all possible future game states
- Picks the move that gives it the best outcome

**Key Concept - Game Tree:**
- Each decision point creates branches (like a tree)
- The AI explores these branches to find the best move
- Maximum depth = 4 (looks 4 moves ahead)

**Alpha-Beta Pruning (Optimization):**
- Without optimization: AI explores ALL branches = very slow
- With pruning: AI **skips branches it knows won't matter** = much faster
- Example: "I already found a good move, this branch won't be better, skip it"
- **Result**: Same quality decision but 10-50x faster!

**Evaluation Function (How AI judges a position):**
- **+15 points** for each coin nearby
- **+50 points** for being close to unlocked exits
- **-100 points** for being close to the monster (penalty)
- **-2 points** for each step distance to nearest coin

---

### **2. A* PATHFINDING (Monster Chasing)**

**What is it?**
- A* is an algorithm that finds the **shortest path** from one point to another
- Used by the monster to chase the leading player

**How does it work?**
The algorithm uses a smart heuristic (guess):
- **g** = actual distance traveled so far
- **h** = estimated distance to target (using Manhattan distance)
- **f** = g + h (total estimated cost)

**Manhattan Distance (Heuristic):**
```
Distance = |x1 - x2| + |y1 - y2|
Example: From (5,5) to (8,10) = |5-8| + |5-10| = 3 + 5 = 8 steps
```
This heuristic is **admissible** (never overestimates), so A* always finds the optimal path.

**Why is A* better than UCS?**
- **UCS (Uniform Cost Search)**: Explores all directions equally = explores many nodes
- **A* (A-Star)**: Uses heuristic to focus on promising directions = explores fewer nodes
- **Result**: A* finds the same solution faster!

---

### **3. CSP (Constraint Satisfaction Problem) - Coin Placement**

**What is it?**
- Instead of randomly placing coins anywhere, CSP places them **strategically**
- Uses backtracking algorithm with constraints

**The 5 Constraints:**
1. Coins must be on **walkable paths** (not walls)
2. Coins must be **at least 3 cells away** from starting positions
3. Coins must be **at least 2 cells away** from each other
4. **No coin placement too close to exits** (avoid trivial wins)
5. Each region of maze gets at least one coin (fair distribution)

**Algorithm: Backtracking with Forward Checking**
```
1. Try to place a coin
2. Check if it violates any constraints
3. If yes: backtrack (undo), try different position
4. If no: continue to next coin
5. Forward checking: immediately remove impossible positions
```

**Why not just random placement?**
- Random: Might place all coins in one corner = unfair
- CSP: Distributes coins evenly, respects distance constraints = fair game

---

## 🌲 MAZE GENERATION (Three Algorithms)

### **1. DFS (Depth-First Search)**
- Digs deeply into one path before backtracking
- Creates **long corridors** (like a long hallway with few branches)
- **Pros**: Simple, creates interesting long paths
- **Cons**: Can create unbalanced mazes

### **2. BFS (Breadth-First Search)**
- Explores all nearby cells before going deeper
- Creates **more distributed mazes** (shorter corridors)
- **Pros**: More balanced structure
- **Cons**: Slightly more complex

### **3. Prim's Algorithm (Selected for Project)**
- Builds the maze by randomly connecting neighboring regions
- Creates **balanced mazes** with moderate corridor length
- **Pros**: Good balance, efficient, predictable structure
- **Cons**: Slightly slower than DFS

**Why Prim's was chosen:**
- Best balance between difficulty and fairness
- Consistent game experience
- Optimal corridor length for strategic gameplay

---

## 📊 PROJECT STRUCTURE

### **Main Components:**

1. **main.py** - Game loop and UI
2. **game_state.py** - Tracks all game information (positions, scores, coins)
3. **ai_player.py** - Minimax algorithm (AI decision-making)
4. **monster_agent.py** - A* pathfinding (monster movement)
5. **csp_module.py** - Constraint solver (fair coin placement)
6. **maze_generator.py** - Creates random mazes
7. **config.py** - All settings (difficulty, weights, algorithms)
8. **renderer.py** - Draws the game on screen
9. **metrics_logger.py** - Records performance data
10. **replay_manager.py** - Saves/loads game replays

### **Data Flow:**
```
Game Loop:
1. Create maze and place coins using CSP
2. Game starts - all agents at starting positions
3. Each turn:
   a. Human makes move (arrow keys)
   b. AI calculates best move (Minimax + Alpha-Beta)
   c. Monster finds path to leader (A*)
   d. Update game state
   e. Render updated board
4. Check win/lose conditions
5. Log metrics (nodes explored, time taken, etc.)
```

---

## 🧪 EXPERIMENTS & RESULTS

### **Experiment 1: Minimax Depth vs Performance**
**Question**: How does looking further ahead affect the AI?

**What we tested:**
- Depth 2: Shallow look-ahead (quick decisions)
- Depth 3: Medium look-ahead
- Depth 4: Deeper look-ahead (slower but smarter)

**Results:**
- Deeper search = fewer nodes explored WITH alpha-beta (pruning is more effective)
- Alpha-beta pruning saved 40-60% of nodes
- Execution time: ~20-50ms per decision

### **Experiment 2: A* vs UCS Pathfinding**
**Question**: Is A* really faster than UCS?

**What we tested:**
- A* with Manhattan distance heuristic
- UCS (baseline, no heuristic)
- Both finding paths through the maze

**Results:**
- A* explored 30-40% fewer nodes
- A* found solutions 2-3x faster
- Both found optimal paths (same path length)

### **Experiment 3: CSP vs Random Coin Placement**
**Question**: Does strategic placement matter?

**What we tested:**
- CSP: Smart placement with constraints
- Random: Just place coins anywhere

**Results:**
- CSP: 0 constraint violations, fair coin distribution
- Random: 3-4 violations per game, unfair advantage
- CSP is significantly more balanced

---

## 💻 KEY CODE CONCEPTS

### **Immutable State Pattern**
All agents work with **copies** of the game state, not the original:
```python
new_state = state.clone()  # Create copy
new_state.apply_move()      # Modify copy
# Original state unchanged - safe for multiple agents
```
**Why?** Multiple agents can evaluate without interfering with each other.

### **Pruning Branches**
```python
# Alpha-Beta Pruning Example
if value >= beta:  # Found something too good
    return value   # Prune remaining branches (don't check them)
```

### **Heuristic Search**
```python
f_score = g + h  # Actual cost + estimated cost
# Prioritize exploring nodes with lower f_score
```

---

## ❓ COMMON VIVA QUESTIONS & ANSWERS

### **1. Why is Minimax good for this game?**
- It's designed for turn-based games where both players are trying to win
- Perfectly handles adversarial situations (AI vs Monster)
- Depth-limited version runs fast enough for real-time decisions

### **2. Can you explain Alpha-Beta Pruning in one sentence?**
"Skip evaluating branches that won't change our best decision because we've already found something better elsewhere."

### **3. Why not just use random decisions for the AI?**
- Random = unpredictable but dumb
- Minimax = predictable (follows logic) and smart (looks ahead)
- Game becomes challenging and interesting

### **4. How do you know A* finds the BEST path?**
- Manhattan distance never overestimates real distance (admissible heuristic)
- With an admissible heuristic, A* is guaranteed to find the optimal solution
- Mathematical proof in AI textbooks

### **5. What happens if the AI runs out of time to calculate?**
- Depth limit saves us! We look ahead exactly 4 moves, never deeper
- Decision time is predictable: always ~20-50ms

### **6. Why does the monster chase whoever has more points?**
- Targets the winning player to make game interesting
- Prevents one player from dominating too easily
- Adds dynamic challenge

### **7. What's the difference between this game and chess?**
- Chess: Two players, alternating turns, both moving pieces
- Our game: Three agents, simultaneous effect, different goals
- Our game: Dynamic element (coins appear, exits unlock)

### **8. Can the AI beat the monster?**
- Yes! If AI collects enough coins and reaches exit first
- Monster is deterministic (uses A*), AI is strategic (uses Minimax)
- Depends on initial positions and luck

### **9. Why use CSP for coins instead of random?**
- CSP ensures fair, balanced placement
- Random might cluster coins (unfair to other player)
- CSP satisfies all constraints automatically

### **10. What's the hardest part of this project?**
- Combining three different AI algorithms in one game
- Making them run efficiently in real-time
- Balancing difficulty (AI too weak = boring, too strong = frustrating)

---

## 🎯 KEY CONCEPTS TO REMEMBER

### **Three AI Algorithms:**
1. **Minimax** → Game-playing (AI decisions)
2. **A*** → Pathfinding (monster chasing)
3. **CSP** → Constraint solving (coin placement)

### **Three Maze Algorithms:**
1. **DFS** → Deep corridors
2. **BFS** → Distributed
3. **Prim's** → Balanced (chosen)

### **Key Optimization:**
- **Alpha-Beta Pruning** → Speeds up Minimax 40-60%
- **Heuristic Search** → A* vs UCS (2-3x faster)
- **Forward Checking** → CSP backtracking (finds solutions faster)

### **Three Important Files:**
1. **config.py** → All settings in one place
2. **game_state.py** → Heart of the game (tracks everything)
3. **main.py** → Game loop (orchestrates everything)

---

## 📋 QUICK CHECKLIST FOR VIVA

Before your viva, make sure you can:

- [ ] Explain the project in 2-3 sentences
- [ ] Draw a diagram of the three agents and how they interact
- [ ] Explain Minimax with a simple example
- [ ] Explain why A* is better than UCS
- [ ] Explain the 5 CSP constraints
- [ ] Compare DFS, BFS, and Prim's algorithms
- [ ] Explain Alpha-Beta Pruning
- [ ] Talk about the game mechanics (turns, scoring, exits)
- [ ] Show you can modify config.py to change difficulty
- [ ] Explain the three experiments and results
- [ ] Talk about trade-offs (speed vs quality decisions)

---

## 🚀 IMPRESSIVE TALKING POINTS

1. **"The game uses three different AI algorithms working together"**
   - Shows broad AI knowledge

2. **"Alpha-Beta Pruning makes the AI 10-50x faster while keeping quality the same"**
   - Shows optimization knowledge

3. **"A* is guaranteed to find optimal paths because Manhattan distance is admissible"**
   - Shows mathematical understanding

4. **"CSP ensures fair coin placement by satisfying multiple constraints simultaneously"**
   - Shows problem-solving approach

5. **"The immutable state pattern lets multiple agents evaluate futures without interference"**
   - Shows software engineering knowledge

6. **"Prim's algorithm was chosen for maze generation because it provides the best balance"**
   - Shows critical thinking

---

## 🎤 HOW TO STRUCTURE YOUR VIVA ANSWER

**For any question, follow this structure:**

1. **Acknowledge** → "Yes, that's an important part..."
2. **Explain Simply** → Give the basic idea in 2-3 sentences
3. **Go Deeper** → Add technical details if asked
4. **Give Example** → Use concrete examples from your code
5. **Connect** → Relate it back to project goals

**Example:**
- Q: "Explain Minimax"
- A: "Minimax is an algorithm where the AI thinks several moves ahead. It assumes both the human and monster play optimally. Then it picks the move that gives it the best outcome. In our case, we look ahead 4 moves, so the AI can see: if I go here, the monster will chase me, then I can grab a coin, and I'll be safer. It works like chess AI."

---

## 💡 FINAL TIPS

1. **Know your numbers:**
   - Maze size: 21×21
   - Coin count: 12
   - Exit unlock: Turn 15
   - AI depth: 4
   - Pruning speedup: 40-60%

2. **Know your algorithms:**
   - AI: Minimax + Alpha-Beta
   - Monster: A* pathfinding
   - Coins: CSP + Backtracking
   - Maze: Prim's algorithm

3. **Show enthusiasm:**
   - Talk about what was interesting to you
   - Explain what was challenging
   - Mention what you learned

4. **Be honest:**
   - If you don't know something, say "I'm not sure, but I think..."
   - Don't make up details
   - Offer to explore it together

5. **Ask clarifying questions:**
   - "Do you want more technical detail or the simple explanation?"
   - Shows you understand depth of knowledge

---

## 📚 QUICK REFERENCE

| Component | Algorithm | Purpose |
|-----------|-----------|---------|
| AI Player | Minimax + Alpha-Beta | Make smart game decisions |
| Monster | A* Search | Chase the leading player |
| Coins | CSP + Backtracking | Fair strategic placement |
| Maze | Prim's Algorithm | Generate balanced paths |
| Rendering | PIL + Tkinter | Display game visually |
| Metrics | Logger | Track performance data |
| Replays | Manager | Save/load game recordings |

---

## 🎓 YOU'VE GOT THIS!

Remember: You built this from scratch. You understand it better than anyone else. The examiner wants to learn from you. Be confident, be clear, and explain like you're teaching a friend.

**Good luck! 🍀**

---

*Last Updated: June 2, 2026*

Tower Defense PRO - Nature Edition 🏰🌳
A feature-rich tower defense game built with Pygame, featuring multiple pathfinding algorithms, difficulty levels, and an immersive nature-themed aesthetic.

🎮 Game Features
Core Gameplay
Strategic Tower Placement: Build defensive towers along the monster path

Dynamic Pathfinding: Monsters automatically find their way from start to goal

Multiple Algorithms: Choose between A* and Dijkstra pathfinding

Tower Upgrades: Enhance your towers' damage, range, and fire rate

Base Expansion: Expand your goal area for more strategic defense

Visual Elements
Nature Theme: Grass tiles with random trees and flowers

Visual Feedback: Tower level indicators, health bars, and laser effects

Color-Coded Elements: Clear visual distinction for different game elements

Smooth Animations: Monsters move smoothly along calculated paths

🎯 How to Play
Controls
Left Click: Place towers (costs 50 gold)

Right Click: Remove towers (refunds 25 gold) or remove start/goal points

U Key: Upgrade selected tower (cost increases with level)

B Key: Expand base from a goal node (costs 100 gold)

1, 2, 3 Keys: Switch difficulty (Easy, Medium, Hard)

A Key: Switch to A* algorithm

D Key: Switch to Dijkstra algorithm

Game Elements
Nodes/Tiles
Green (Grass): Regular terrain, can be built on

Blue: Start point - where monsters spawn

Orange: Goal point - where monsters try to reach

Brown: Current path - shows the route monsters will take

Dark Grey: Tower - defensive structure

Trees & Flowers: Decorative elements on grass tiles

Towers
Level 1: Basic tower (Grey center)

Level 2: Improved tower (Cyan center)

Level 3: Advanced tower (Yellow center)

Level 4+: Elite tower (Red center)

Each upgrade increases: damage, range, and fire rate

Monsters
Red: Basic monster

Purple: Regenerating monster (Hard difficulty)

Health bars show remaining HP

Speed varies by difficulty

Difficulty Levels
Easy (1): Slower monsters, lower health, normal spawn rate

Medium (2): Balanced difficulty

Hard (3): Fast, high-health monsters with regeneration

🧮 Pathfinding Algorithms
A* Algorithm
Uses heuristic (Manhattan distance) for faster pathfinding

Generally finds paths more quickly

Good for larger maps

Dijkstra's Algorithm
Guarantees shortest path

No heuristic, explores equally in all directions

More predictable but potentially slower

Both algorithms automatically recalculate paths when towers are placed/removed or when base is expanded.

💰 Economy System
Starting Gold: 300

Tower Cost: 50 gold

Tower Refund: 25 gold

Base Expansion: 100 gold

Monster Rewards: 10-30 gold based on difficulty

Tower Upgrades: 90 gold (increases with level)

🏗️ Technical Architecture
Core Classes
Node
Represents each cell in the grid:

Position management

Tower attributes (level, damage, range, cooldown)

Pathfinding neighbors

Visual decoration (trees/flowers)

Upgrade system

Monster
Handles enemy units:

Movement along calculated path

Health management

Difficulty-based attributes

Regeneration mechanic (Hard mode)

Death and reward system

Key Functions
Pathfinding
Solve_A_Star(): Implements A* search algorithm

Solve_Dijkstra(): Implements Dijkstra's algorithm

h(): Manhattan distance heuristic for A*

get_path(): Reconstructs path from search results

Game Management
make_grid(): Initializes the game grid

get_mouse_click(): Converts screen coordinates to grid positions

draw_ui(): Renders the game interface

clear_path(): Resets path visualization

🎨 Visual Design
Color Scheme
Grass: (34, 139, 34) - Forest Green

Tower: (50, 50, 50) - Dark Grey

Start: (60, 60, 255) - Blue

Goal: (255, 165, 0) - Orange

Path: (139, 69, 19) - Brown

UI Background: (30, 30, 30) - Dark Grey

Visual Effects
Drop shadows on monsters

Gradient health bars

Tower level indicators

Laser effects with color coding

Decorative nature elements

🚀 Getting Started
Prerequisites
bash
pip install pygame
Running the Game
bash
python tower_defense.py
Game Window
Width: 800 pixels

Height: 850 pixels (800 for grid, 50 for UI)

Grid Size: 50x50 cells

🎯 Strategy Tips
Early Game: Build towers strategically to create a maze effect

Upgrade Priority: Focus on upgrading towers near the start for maximum damage

Base Expansion: Expand your base to create multiple entry points

Algorithm Choice: Use A* for faster pathfinding, Dijkstra for guaranteed shortest paths

Hard Mode: Build more towers and upgrade quickly to handle regenerating monsters

🔧 Customization
You can modify game parameters:

tower_cost: Change tower pricing

spawn_delay: Adjust monster spawn rate

difficulty values: Modify monster stats per difficulty

width/height: Change game window size

Rows: Adjust grid resolution

🐛 Known Issues & Limitations
Pathfinding recalculation can cause brief performance spikes

Tower lasers may not display correctly during fast frame rates

Maximum of 4 goal nodes can be placed

📝 License
Feel free to use, modify, and distribute this code for educational and personal projects.

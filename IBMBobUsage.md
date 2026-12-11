
# IBM Bob Usage Instructions

## Project Name
Pond Bank Erosion Tiles

## Objective

Build a complete beginner-friendly desktop application using Python and Tkinter.

The application should simulate water ripple movement and highlight loose shoreline tiles in a pond.

## Functional Requirements

1. Create a clean and attractive desktop interface.
2. Display a grid representing pond water and shoreline tiles.
3. Use blue colors for water.
4. Use brown colors for shoreline tiles.
5. Highlight loose shoreline tiles in yellow.
6. Add a Simulate Ripple button.
7. Animate a ripple moving towards the shoreline.
8. When a ripple completes, mark one loose tile as eroded.
9. Display eroded tiles in red.
10. Maintain a live erosion loss counter.
11. Add a Reset Simulation button.
12. Ensure the application does not freeze during animations.
13. Display a completion message when all loose tiles have eroded.

## Technical Requirements

- Programming language: Python
- GUI framework: Tkinter
- Drawing: Tkinter Canvas
- Animation: Tkinter after() method
- Avoid unnecessary external dependencies.
- Use object-oriented programming.
- Organize the code into readable functions.
- Include appropriate comments.
- Handle button clicks safely during animations.

## User Interface

The application should contain:

- Application title
- Short project description
- Pond and shoreline grid
- Ripple animation
- Simulate Ripple button
- Reset Simulation button
- Erosion loss counter
- Status message
- Color legend

## Testing Requirements

Verify the following:

1. Application launches successfully.
2. Grid displays correctly.
3. Ripple button starts the animation.
4. Multiple ripple clicks do not overlap.
5. Eroded tiles are highlighted.
6. Erosion counter updates correctly.
7. Reset restores the original grid.
8. Application displays a completion message.
9. No errors occur when all loose tiles have eroded.

## Instructions to IBM Bob

First inspect the existing project files.

Do not unnecessarily replace working code.

Fix any errors and verify the application functionality.

Keep the implementation beginner-friendly and use Python Tkinter.

Do not introduce paid services or unnecessary dependencies.

Ensure the final application runs using:

python main.py

Provide a summary of the files changed and explain how to execute the application.

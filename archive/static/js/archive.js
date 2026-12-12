const grid = document.getElementById('grid-container');
let cols = 2;
let rows = 2;

function addRow() {
rows++;
// Add one new cell for every existing column
for (let i = 0; i < cols; i++) {
    const cell = document.createElement('div');
    cell.className = "cell"
    cell.textContent = `R${rows}C${i + 1}`;
    grid.appendChild(cell);
}
}

function addColumn() {
cols++;
// Update CSS grid columns template
grid.style.gridTemplateColumns = `repeat(${cols}, 1fr)`;

// Insert a new cell at the end of each existing row
for (let r = 0; r < rows; r++) {
    const cell = document.createElement('div');
    cell.textContent = `R${r + 1}C${cols}`;
    cell.className = "cell"
    // Calculate exact index to place cell at the end of row 'r'
    const insertIndex = (r + 1) * cols - 1;
    grid.insertBefore(cell, grid.children[insertIndex] || null);
}
}
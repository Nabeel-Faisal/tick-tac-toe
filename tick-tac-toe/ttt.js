const boardEl = document.getElementById('board');
const statusEl = document.getElementById('status');
const resetBtn = document.getElementById('reset');
const modeSel = document.getElementById('mode');
const aiTypeSel = document.getElementById('aiType');
const firstSel = document.getElementById('first');

let board = Array(9).fill('');
let current = 'X';
let gameOver = false;

function render() {
  boardEl.innerHTML = '';
  for (let i = 0; i < 9; i++) {
    const c = document.createElement('div');
    c.className = 'cell';
    c.textContent = board[i] || '';
    c.onclick = () => onClick(i);
    boardEl.appendChild(c);
  }
}

function checkWinner(b) {
  const wins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
  for (const [a,b1,c] of wins) {
    if (b[a] && b[a] === b[b1] && b[a] === b[c]) return b[a];
  }
  return null;
}

function boardFull(b) { return b.every(x => x); }

function aiMoveJS(mode, aiPlayer) {
  const empties = board.map((v,i)=>v?null:i).filter(x=>x!==null);
  if (mode === 'random') return empties[Math.floor(Math.random()*empties.length)];

  // minimax
  const opponent = aiPlayer === 'X' ? 'O' : 'X';
  function minimax(b, player) {
    const w = checkWinner(b);
    if (w === aiPlayer) return {score:1};
    if (w === opponent) return {score:-1};
    if (boardFull(b)) return {score:0};
    let best = player === aiPlayer ? {score:-2} : {score:2};
    for (let i=0;i<9;i++) if (!b[i]) {
      b[i] = player;
      const res = minimax(b, player===aiPlayer?opponent:aiPlayer);
      b[i] = '';
      if (player===aiPlayer) {
        if (res.score > best.score) best = {score:res.score, move:i};
      } else {
        if (res.score < best.score) best = {score:res.score, move:i};
      }
    }
    return best;
  }
  const res = minimax(board.slice(), aiPlayer);
  return res.move != null ? res.move : empties[Math.floor(Math.random()*empties.length)];
}

function onClick(i) {
  if (gameOver) return;
  const mode = modeSel.value;
  if (mode === 'ai' && current !== (firstSel.value === 'human' ? 'X' : 'O') && board[i]) return; // prevent wrong player click
  if (board[i]) return;
  board[i] = current;
  afterMove();
}

function afterMove() {
  render();
  const w = checkWinner(board);
  if (w) {
    statusEl.textContent = `${w} wins!`;
    gameOver = true; return;
  }
  if (boardFull(board)) { statusEl.textContent = `Draw`; gameOver=true; return; }
  current = current === 'X' ? 'O' : 'X';
  if (modeSel.value === 'ai') {
    const humanFirst = firstSel.value === 'human';
    const human = humanFirst ? 'X' : 'O';
    const aiPlayer = human === 'X' ? 'O' : 'X';
    if (current === aiPlayer && !gameOver) {
      const move = aiMoveJS(aiTypeSel.value, aiPlayer);
      board[move] = current;
      afterMove();
    }
  }
}

function reset() {
  board = Array(9).fill('');
  current = 'X';
  gameOver = false;
  statusEl.textContent = '';
  render();
  // if AI goes first
  if (modeSel.value === 'ai' && firstSel.value === 'ai') {
    const aiPlayer = 'X';
    const move = aiMoveJS(aiTypeSel.value, aiPlayer);
    board[move] = aiPlayer;
    current = 'O';
    render();
  }
}

resetBtn.onclick = reset;
modeSel.onchange = () => { document.getElementById('aiTypeLabel').style.display = modeSel.value==='ai'?'inline-block':'none'; document.getElementById('firstLabel').style.display = modeSel.value==='ai'?'inline-block':'none'; reset(); };
render();

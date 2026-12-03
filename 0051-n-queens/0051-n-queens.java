import java.util.*;

class Solution {
    public void backtrack(int row,
    Set<Integer> column, Set<Integer> Diagonal
    , Set<Integer> Antidiagonal
    , List<List<String>> board
    , char [][] game, int n) {
        if (row == n) {
            List<String> boards = new ArrayList<String>();
            for (char [] r : game) {
                boards.add(new String(r));
            }
            board.add(boards);
            return;
        }
        for (int col = 0; col < n; col++) {
            int diag = col - row;
            int antidiag = col + row;
            if (column.contains(col) || Diagonal.contains(diag) || Antidiagonal.contains(antidiag)) {
                continue;
            }
            column.add(col);
            Diagonal.add(diag);
            Antidiagonal.add(antidiag);
            game[row][col] = 'Q';
            backtrack(row + 1, column, Diagonal, Antidiagonal, board, game, n);
            column.remove(col);
            Diagonal.remove(diag);
            Antidiagonal.remove(antidiag);
            game[row][col] = '.';
        }
    }

    public List<List<String>> solveNQueens(int n) {
        List<List<String>> board = new ArrayList<List<String>>();
        Set<Integer> column = new HashSet<Integer>();
        Set<Integer> Diagonal = new HashSet<Integer>();
        Set<Integer> Antidiagonal = new HashSet<Integer>();
        int row = 0;
        char [][] game = new char[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(game[i], '.');
        }
        backtrack(row, column, Diagonal, Antidiagonal, board, game, n);
        return board;
    }
}
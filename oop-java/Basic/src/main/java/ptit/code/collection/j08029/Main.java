package ptit.code.collection.j08029;

import java.util.*;

public class Main {

    private static final int[] dx = {-2, -2, -1, -1, 1, 1, 2, 2};
    private static final int[] dy = {-1, 1, -2, 2, -2, 2, -1, 1};

    private static int bfs(String start, String end) {
        int sx = start.charAt(0) - 'a';
        int sy = start.charAt(1) - '1';

        int ex = end.charAt(0) - 'a';
        int ey = end.charAt(1) - '1';

        Queue<int[]> q = new ArrayDeque<>();
        int[][] dist = new int[8][8];

        for (int[] row : dist) {
            Arrays.fill(row, -1);
        }

        q.offer(new int[]{sx, sy});
        dist[sx][sy] = 0;

        while (!q.isEmpty()) {
            int[] cur = q.poll();

            int x = cur[0];
            int y = cur[1];

            if (x == ex && y == ey) {
                return dist[x][y];
            }

            for (int i = 0; i < 8; ++i) {
                int nx = x + dx[i];
                int ny = y + dy[i];

                if (nx >= 0 && nx < 8 && ny >= 0 && ny < 8
                        && dist[nx][ny] == -1) {

                    dist[nx][ny] = dist[x][y] + 1;
                    q.offer(new int[]{nx, ny});
                }
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();

        while (test-- > 0) {
            String start = sc.next();
            String end = sc.next();

            System.out.println(bfs(start, end));
        }
    }
}
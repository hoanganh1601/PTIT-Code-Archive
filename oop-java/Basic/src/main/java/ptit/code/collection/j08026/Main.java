package ptit.code.collection.j08026;

import java.util.*;

public class Main {

    private static final int MAX = 20001;

    private static int bfs(int s, int t) {
        Queue<Integer> q = new ArrayDeque<>();
        int[] dist = new int[MAX];
        Arrays.fill(dist, -1);

        q.offer(s);
        dist[s] = 0;

        while (!q.isEmpty()) {
            int x = q.poll();

            if (x == t) return dist[x];

            // Thao tác trừ 1
            if (x > 1 && dist[x - 1] == -1) {
                q.offer(x - 1);
                dist[x - 1] = dist[x] + 1;
            }

            // Thao tác nhân 2
            if (x < t && dist[x * 2] == -1) {
                q.offer(x * 2);
                dist[x * 2] = dist[x] + 1;
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();

        while (test-- > 0) {
            int s = sc.nextInt();
            int t = sc.nextInt();

            System.out.println(bfs(s, t));
        }
    }
}
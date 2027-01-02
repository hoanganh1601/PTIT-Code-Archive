package ptit.code.collection.j08025;

import java.util.*;

public class Main {

    private static final int[] left = {3, 0, 2, 4, 1, 5};
    private static final int[] right = {0, 4, 1, 3, 5, 2};

    private static String rotate(String s, int[] a) {
        StringBuilder sb = new StringBuilder();

        for (int x : a) {
            sb.append(s.charAt(x));
        }

        return sb.toString();
    }

    private static int bfs(String start, String end) {
        Queue<String> q = new ArrayDeque<>();
        HashMap<String, Integer> dist = new HashMap<>();

        q.offer(start);
        dist.put(start, 0);

        while (!q.isEmpty()) {
            String s = q.poll();

            if (s.equals(end)) {
                return dist.get(s);
            }

            String s1 = rotate(s, left);
            String s2 = rotate(s, right);

            if (!dist.containsKey(s1)) {
                q.offer(s1);
                dist.put(s1, dist.get(s) + 1);
            }

            if (!dist.containsKey(s2)) {
                q.offer(s2);
                dist.put(s2, dist.get(s) + 1);
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();

        while (test-- > 0) {
            StringBuilder start = new StringBuilder();
            StringBuilder end = new StringBuilder();

            for (int i = 0; i < 6; ++i) {
                start.append(sc.next());
            }

            for (int i = 0; i < 6; ++i) {
                end.append(sc.next());
            }

            System.out.println(bfs(start.toString(), end.toString()));
        }
    }
}

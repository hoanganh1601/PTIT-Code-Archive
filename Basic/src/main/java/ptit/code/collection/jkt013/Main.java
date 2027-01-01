package ptit.code.collection.jkt013;

import java.util.*;

public class Main {
    private static void solve(int n) {
        Queue<String> q = new ArrayDeque<>();
        ArrayList<String> list = new ArrayList<>();

        q.offer("6");
        q.offer("8");

        while (!q.isEmpty()) {
            String s = q.poll();

            list.add(s);

            if (s.length() < n) {
                q.offer(s + "6");
                q.offer(s + "8");
            }
        }

        System.out.println(list.size());

        StringBuilder sb = new StringBuilder();

        for (int i = list.size() - 1; i >= 0; --i) {
            sb.append(list.get(i)).append(" ");
        }

        System.out.println(sb.toString().trim());
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();

        while (test-- > 0) {
            int n = sc.nextInt();
            solve(n);
        }
    }
}

package ptit.code.string.j03031;

import java.io.*;

public class Main {
    private static boolean check(String s, int k) {
        if (s.length() < 26) return false;

        boolean[] visited = new boolean[26];
        int dem = 0;

        for (char x : s.toCharArray()) {
            if (x >= 'a' && x <= 'z' && !visited[x - 'a']) {
                visited[x - 'a'] = true;
                ++dem;
            }
        }

        return 26 - dem <= k;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int test = Integer.parseInt(br.readLine().trim());

        while (test-- > 0) {
            String s = br.readLine();
            int k = Integer.parseInt(br.readLine().trim());

            System.out.println(check(s, k) ? "YES" : "NO");
        }
    }
}

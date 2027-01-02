package ptit.code.string.j03037;

import java.io.*;

public class Main {
    static int solve(String[] s) {
        if (s.length <= 1) return 0;

        int ans = Integer.MAX_VALUE;
        for (String target : s) {
            int sum = 0;
            for (String x : s) {
                if (x.length() != target.length()) return -1;

                int steps = (x + x).indexOf(target);
                if (steps == -1) return -1;
                sum += steps;
            }
            ans = Math.min(ans, sum);
        }
        return ans;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, "UTF-8"));

        String line;
        do {
            line = br.readLine();
            if (line == null) return;
            line = line.replace("\uFEFF", "").trim();
        } while (line.isEmpty());

        int n = Integer.parseInt(line);
        if (n < 1 || n > 50) return;

        String[] s = new String[n];
        for (int i = 0; i < n; ++i) {
            s[i] = br.readLine();
            if (s[i] == null) return;
        }

        System.out.println(solve(s));
    }
}

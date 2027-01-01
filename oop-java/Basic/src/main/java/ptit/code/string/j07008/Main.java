package ptit.code.string.j07008;

import java.io.*;
import java.util.*;

public class Main {
    private static int n;
    private static int[] a;
    private static ArrayList<String> res = new ArrayList<>();

    private static void Try(int start, int last, String s, int count) {
        for (int i = start; i < n; ++i) {
            if (a[i] > last) {
                String tmp = s.isEmpty() ? "" + a[i] : s + " " + a[i];

                if (count + 1 >= 2) {
                    res.add(tmp);
                }

                Try(i + 1, a[i], tmp, count + 1);
            }
        }
    }

    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("DAYSO.in"));

        n = sc.nextInt();
        a = new int[n];

        for (int i = 0; i < n; ++i) {
            a[i] = sc.nextInt();
        }

        Try(0, 0, "", 0);

        Collections.sort(res);

        PrintWriter out = new PrintWriter(System.out);
        for (String x : res) {
            out.println(x);
        }
        out.flush();
    }
}

package ptit.code.lap_trinh_java_co_ban.j020356;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int s = sc.nextInt();

        if (s > 9 * n || (s == 0 && n > 1)) {
            System.out.println("-1 -1");
            return;
        }

        if (s == 0) {
            System.out.println("0 0");
            return;
        }

        int[] min = new int[n];
        int[] max = new int[n];

        // Tim so lon nhat
        int sum = s;
        for (int i = 0; i < n; ++i) {
            max[i] = Math.min(9, sum);
            sum -= max[i];
        }

        // Tim so nho nhat
        sum = s - 1;
        for (int i = n - 1; i >= 0; --i) {
            min[i] = Math.min(9, sum);
            sum -= min[i];
        }

        min[0]++;

        for (int x : min) System.out.print(x);
        System.out.print(" ");
        for (int x : max) System.out.print(x);
    }
}

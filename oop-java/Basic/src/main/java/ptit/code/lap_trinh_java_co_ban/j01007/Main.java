package ptit.code.lap_trinh_java_co_ban.j01007;

import java.util.Scanner;

public class Main {

    static long[] fibo = new long[93];

    public static void init() {
        fibo[0] = 0;
        fibo[1] = 1;
        for (int i = 2; i <= 92; ++i) {
            fibo[i] = fibo[i - 1] + fibo[i - 2];
        }
    }

    public static void main(String[] args) {
        init();
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();
        while(test-- > 0) {
            long n = sc.nextLong();
            boolean check = false;
            for (int i = 0; i <= 92; ++i) {
                if(n == fibo[i]) {
                    check = true;
                    break;
                }
            }

            if(check) System.out.println("YES");
            else System.out.println("NO");
        }
    }
}


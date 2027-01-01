package ptit.code.lap_trinh_java_co_ban.j01013;

import java.util.Scanner;

public class Main {

    private static int[] prime = new int[2000001];
    private static void init() {
        for (int i = 2; i * i < 2000001; ++i) {
            if(prime[i] == 0) {
                for (int j = i * i; j < 2000001; j += i) {
                    if(prime[j] == 0) prime[j] = i;
                }
            }
        }

        for (int i = 2; i < 2000001; ++i) {
            if(prime[i] == 0) prime[i] = i;
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        init();

        int num = sc.nextInt();
        long res = 0;

        for (int i = 1; i <= num; ++i) {
            int tmp = sc.nextInt();
            while(tmp != 1) {
                res += (long) prime[tmp];
                tmp /= prime[tmp];
            }

        }
        System.out.print(res);

        sc.close();
    }
}


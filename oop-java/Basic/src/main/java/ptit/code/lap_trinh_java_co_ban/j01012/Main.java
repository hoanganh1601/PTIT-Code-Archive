package ptit.code.lap_trinh_java_co_ban.j01012;

import java.util.Scanner;

public class Main {
    private static int countDiv(int num) {
        int cnt2 = 0;
        while(num % 2 == 0) {
            ++cnt2;
            num /= 2;
        }

        int res = cnt2;
        for (int i = 3; i * i <= num; i += 2) {
            if(num % i == 0) {
                int tmp = 0;
                while(num % i == 0) {
                    ++tmp;
                    num /= i;
                }

                res *= (tmp + 1);
            }
        }

        if(num > 1) {
            res *= 2;
        }

        return res;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            int n = sc.nextInt();
            if(n % 2 == 1) {
                System.out.println(0);
                continue;
            }
            System.out.println(countDiv(n));
        }
    }
}


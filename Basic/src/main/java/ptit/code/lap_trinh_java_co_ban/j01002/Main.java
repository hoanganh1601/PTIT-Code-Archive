package ptit.code.lap_trinh_java_co_ban.j01002;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();
        while(test-- > 0) {
            long n = sc.nextLong();
            long res = n * (n + 1) / 2;
            System.out.println(res);
        }

    }
}

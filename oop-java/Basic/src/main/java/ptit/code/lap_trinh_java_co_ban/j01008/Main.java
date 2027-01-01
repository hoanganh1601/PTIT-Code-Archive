package ptit.code.lap_trinh_java_co_ban.j01008;

import java.util.Scanner;

public class Main {
    public static void convert(int num) {
        for (int i = 2; i * i <= num; ++i) {
            if(num % i == 0) {
                int cnt = 0;
                while(num % i == 0) {
                    ++cnt;
                    num /= i;
                }
                System.out.print(i + "(" + cnt + ") ");
            }
        }

        if(num > 1) {
            System.out.print(num + "(" + 1 + ") ");
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();
        for (int i = 1; i <= test; ++i) {
            int num = sc.nextInt();

            System.out.print("Test " + i + ": ");
            convert(num);
            System.out.println();
        }
    }
}

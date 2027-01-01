package ptit.code.lap_trinh_java_co_ban.j01004;

import java.util.Scanner;

public class Main {
    public static boolean checkPrime(int n) {
        if(n <= 1) return false;
        else if(n == 2 || n == 3) return true;
        else if(n % 2 == 0 || n % 3 == 0) return false;
        else {
            for (int i = 5; i * i <= n; i += 6) {
                if(n % i == 0 || n % (i + 2) == 0) return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            int num = sc.nextInt();
            if(checkPrime(num)) System.out.println("YES");
            else System.out.println("NO");
        }
    }
}

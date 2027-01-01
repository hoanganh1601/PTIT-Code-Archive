package ptit.code.lap_trinh_java_co_ban.j01001;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int width = sc.nextInt(), length = sc.nextInt();

        if(width <= 0 || length <= 0) {
            System.out.print(0);
            return;
        }

        int perimeter = 2 * (width + length);
        int square = width * length;

        System.out.print(perimeter + " " + square);
    }
}

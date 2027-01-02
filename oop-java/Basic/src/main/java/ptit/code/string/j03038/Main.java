package ptit.code.string.j03038;

import java.util.HashSet;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();

        HashSet<Character> se = new HashSet<>();
        for (char x : s.toCharArray()) {
            se.add(x);
        }

        System.out.println(se.size());
    }
}

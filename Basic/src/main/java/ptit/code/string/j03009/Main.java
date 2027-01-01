package ptit.code.string.j03009;

import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        sc.nextLine();
        while(test-- > 0) {
            String a = sc.nextLine(), b = sc.nextLine();
            String[] t1 = a.trim().split("\\s+");
            String[] t2 = b.trim().split("\\s+");

            Set<String> s1 = new HashSet<>(Arrays.asList(t2));
            Set<String> res = new TreeSet<>();

            for (String tmp : t1) {
                if(!s1.contains(tmp)) {
                    res.add(tmp);
                }
            }

            for (String x : res) {
                System.out.print(x + " ");
            }
            System.out.println();
        }
        sc.close();
    }
}

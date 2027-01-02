package ptit.code.vao_ra_file.j07042;

import java.io.*;
import java.util.*;

class Pair implements Serializable, Comparable<Pair> {
    private int first, second;

    public Pair(int first, int second) {
        this.first = first;
        this.second = second;
    }

    public int getFirst() {
        return first;
    }

    public int getSecond() {
        return second;
    }

    public int compareTo(Pair o) {
        return this.first - o.first;
    }

    public String toString() {
        return "(" + first + ", " + second + ")";
    }
}

public class Main {

    private static int gcd(int a, int b) {
        while (b != 0) {
            int tmp = a % b;
            a = b;
            b = tmp;
        }
        return a;
    }

    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectInputStream o = new ObjectInputStream(
                new FileInputStream("DATA.in")
        );

        ArrayList<Pair> a = (ArrayList<Pair>) o.readObject();
        o.close();

        Collections.sort(a);

        HashSet<String> h = new HashSet<>();

        for (Pair i : a) {
            if (i.getFirst() < i.getSecond()
                    && gcd(i.getFirst(), i.getSecond()) == 1
                    && !h.contains(i.toString())) {

                h.add(i.toString());
                System.out.println(i);
            }
        }
    }
}

package ptit.code.vao_ra_file.j07072;

import java.io.*;
import java.util.*;

class HoTen implements Comparable<HoTen> {
    private String hoTen, ten, hoVaDem;

    public HoTen(String s) {
        String[] a = s.trim().toLowerCase(Locale.ROOT).split("\\s+");

        for (int i = 0; i < a.length; ++i) {
            a[i] = Character.toUpperCase(a[i].charAt(0))
                    + a[i].substring(1);
        }

        this.hoTen = String.join(" ", a);
        this.ten = a[a.length - 1];
        this.hoVaDem = String.join(" ", Arrays.copyOf(a, a.length - 1));
    }

    @Override
    public int compareTo(HoTen other) {
        int cmp = this.ten.compareTo(other.ten);

        if (cmp != 0) return cmp;

        return this.hoVaDem.compareTo(other.hoVaDem);
    }

    @Override
    public String toString() {
        return hoTen;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("DANHSACH.in"));

        ArrayList<HoTen> ds = new ArrayList<>();

        while (sc.hasNextLine()) {
            String s = sc.nextLine().trim();

            if (!s.isEmpty()) {
                ds.add(new HoTen(s));
            }
        }

        sc.close();

        Collections.sort(ds);

        for (HoTen x : ds) {
            System.out.println(x);
        }
    }
}

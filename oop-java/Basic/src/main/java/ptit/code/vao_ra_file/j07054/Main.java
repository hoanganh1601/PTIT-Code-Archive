package ptit.code.vao_ra_file.j07054;

import java.io.*;
import java.util.*;

class SinhVien implements Comparable<SinhVien> {
    private String ma, ten;
    private int tong;

    public SinhVien(int id, String ten, int a, int b, int c) {
        this.ma = String.format("SV%02d", id);
        this.ten = chuanHoa(ten);
        this.tong = 3 * a + 3 * b + 2 * c;
    }

    private String chuanHoa(String ten) {
        String[] a = ten.trim().toLowerCase().split("\\s+");

        for (int i = 0; i < a.length; ++i) {
            a[i] = Character.toUpperCase(a[i].charAt(0))
                    + a[i].substring(1);
        }

        return String.join(" ", a);
    }

    public int getTong() {
        return tong;
    }

    @Override
    public int compareTo(SinhVien other) {
        if (this.tong != other.tong) {
            return Integer.compare(other.tong, this.tong);
        }
        return this.ma.compareTo(other.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " "
                + String.format(Locale.US, "%.2f", tong / 8.0);
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("BANGDIEM.in"));

        int n = Integer.parseInt(sc.nextLine().trim());
        ArrayList<SinhVien> ds = new ArrayList<>();

        for (int i = 1; i <= n; ++i) {
            String ten = sc.nextLine();
            int a = Integer.parseInt(sc.nextLine().trim());
            int b = Integer.parseInt(sc.nextLine().trim());
            int c = Integer.parseInt(sc.nextLine().trim());

            ds.add(new SinhVien(i, ten, a, b, c));
        }

        sc.close();

        Collections.sort(ds);

        int hang = 1;

        for (int i = 0; i < n; ++i) {
            if (i > 0 && ds.get(i).getTong() != ds.get(i - 1).getTong()) {
                hang = i + 1;
            }

            System.out.println(ds.get(i) + " " + hang);
        }
    }
}
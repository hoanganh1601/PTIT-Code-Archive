package ptit.code.vao_ra_file.j07055;

import java.io.*;
import java.util.*;

class SinhVien implements Comparable<SinhVien> {
    private String ma, ten;
    private double diem;

    public SinhVien(int id, String ten, int lt, int th, int thi) {
        this.ma = String.format("SV%02d", id);
        this.ten = chuanHoa(ten);
        this.diem = (25 * lt + 35 * th + 40 * thi) / 100.0;
    }

    private String chuanHoa(String ten) {
        String[] a = ten.trim().toLowerCase().split("\\s+");

        for (int i = 0; i < a.length; ++i) {
            a[i] = Character.toUpperCase(a[i].charAt(0)) + a[i].substring(1);
        }

        return String.join(" ", a);
    }

    private String xepLoai() {
        if (diem >= 8) return "GIOI";
        if (diem >= 6.5) return "KHA";
        if (diem >= 5) return "TRUNG BINH";
        return "KEM";
    }

    @Override
    public int compareTo(SinhVien other) {
        return Double.compare(other.diem, this.diem);
    }

    @Override
    public String toString() {
        return String.format(Locale.US, "%s %s %.2f %s", ma, ten, diem, xepLoai());
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("BANGDIEM.in"));

        int n = Integer.parseInt(sc.nextLine().trim());
        ArrayList<SinhVien> ds = new ArrayList<>();

        for (int i = 1; i <= n; ++i) {
            String ten = sc.nextLine();
            int lt = Integer.parseInt(sc.nextLine().trim());
            int th = Integer.parseInt(sc.nextLine().trim());
            int thi = Integer.parseInt(sc.nextLine().trim());

            ds.add(new SinhVien(i, ten, lt, th, thi));
        }

        sc.close();

        Collections.sort(ds);

        for (SinhVien sv : ds) {
            System.out.println(sv);
        }
    }
}

package ptit.code.vao_ra_file.j07081;

import java.io.*;
import java.util.*;

class SinhVien implements Comparable<SinhVien> {
    private String ma, hoTen, sdt, email;
    private String ten, hoDem;

    public SinhVien(String ma, String hoTen, String sdt, String email) {
        this.ma = ma;
        this.hoTen = hoTen;
        this.sdt = sdt;
        this.email = email;

        int pos = hoTen.lastIndexOf(' ');
        this.ten = hoTen.substring(pos + 1);
        this.hoDem = pos == -1 ? "" : hoTen.substring(0, pos);
    }

    @Override
    public int compareTo(SinhVien other) {
        int cmp = ten.compareTo(other.ten);
        if (cmp != 0) return cmp;

        cmp = hoDem.compareTo(other.hoDem);
        if (cmp != 0) return cmp;

        return ma.compareTo(other.ma);
    }

    @Override
    public String toString() {
        return ma + " " + hoTen + " " + sdt + " " + email;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("SINHVIEN.in"));

        int n = Integer.parseInt(sc.nextLine().trim());
        ArrayList<SinhVien> ds = new ArrayList<>();

        for (int i = 0; i < n; i++) {
            String ma = sc.nextLine().trim();
            String hoTen = sc.nextLine().trim();
            String sdt = sc.nextLine().trim();
            String email = sc.nextLine().trim();

            ds.add(new SinhVien(ma, hoTen, sdt, email));
        }

        sc.close();

        Collections.sort(ds);

        for (SinhVien sv : ds) {
            System.out.println(sv);
        }
    }
}
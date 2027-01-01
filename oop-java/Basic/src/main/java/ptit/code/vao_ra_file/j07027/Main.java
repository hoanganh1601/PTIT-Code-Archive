package ptit.code.vao_ra_file.j07027;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.Scanner;

class SinhVien {
    private String ma, ten, sdt;

    public SinhVien(String ma, String ten, String sdt) {
        this.ma = ma;
        this.ten = ten;
        this.sdt = sdt;
    }

    public String getMa() {
        return ma;
    }

    public String getTen() {
        return ten;
    }

    public String getSdt() {
        return sdt;
    }
}

class BaiTap {
    private int nhom;
    private String ten;

    public BaiTap(int nhom, String ten) {
        this.nhom = nhom;
        this.ten = ten;
    }

    public int getNhom() {
        return nhom;
    }

    public String getTen() {
        return ten;
    }
}

class Nhom implements Comparable<Nhom> {
    private BaiTap baiTap;
    private SinhVien sinhVien;

    public Nhom(BaiTap baiTap, SinhVien sinhVien) {
        this.baiTap = baiTap;
        this.sinhVien = sinhVien;
    }

    @Override
    public String toString() {
        return sinhVien.getMa() + " " + sinhVien.getTen() + " " + sinhVien.getSdt() + " " +
                baiTap.getNhom() + " " + baiTap.getTen();
    }

    @Override
    public int compareTo(Nhom other) {
        return this.sinhVien.getMa().compareTo(other.sinhVien.getMa());
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc1 = new Scanner(new File("SINHVIEN.in"));
        Scanner sc2 = new Scanner(new File("BAITAP.in"));
        Scanner sc3 = new Scanner(new File("NHOM.in"));

        HashMap<String, SinhVien> map1 = new HashMap<>();
        HashMap<Integer, BaiTap> map2 = new HashMap<>();
        ArrayList<Nhom> nhom = new ArrayList<>();

        int n = Integer.parseInt(sc1.nextLine());
        for (int i = 1; i <= n; ++i) {
            String ma = sc1.nextLine(), ten = sc1.nextLine(), sdt = sc1.nextLine();
            map1.put(ma, new SinhVien(ma, ten, sdt));
        }

        int m = Integer.parseInt(sc2.nextLine());
        for (int i = 1; i <= m; ++i) {
            String ten = sc2.nextLine();
            map2.put(i, new BaiTap(i, ten));
        }

        for (int i = 1; i <= n; ++i) {
            String ma = sc3.next();
            int so = sc3.nextInt();

            nhom.add(new Nhom(map2.get(so), map1.get(ma)));
        }
        Collections.sort(nhom);

        for (Nhom nds : nhom) {
            System.out.println(nds);
        }

        sc1.close();
        sc2.close();
        sc3.close();
    }
}

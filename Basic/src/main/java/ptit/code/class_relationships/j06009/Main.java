package ptit.code.class_relationships.j06009;

import java.io.*;
import java.util.*;

class KhachHang {
    private String ma, ten, gioiTinh, ngaySinh, diaChi;

    public KhachHang(int ma, String ten, String gioiTinh, String ngaySinh, String diaChi) {
        this.ma = String.format("KH%03d", ma);
        this.ten = ten;
        this.gioiTinh = gioiTinh;
        this.ngaySinh = ngaySinh;
        this.diaChi = diaChi;
    }

    public String getMa() {
        return ma;
    }

    @Override
    public String toString() {
        return ten + " " + diaChi;
    }
}

class MatHang {
    private String ma, ten, donVi;
    private long giaMua, giaBan;

    public MatHang(int ma, String ten, String donVi, long giaMua, long giaBan) {
        this.ma = String.format("MH%03d", ma);
        this.ten = ten;
        this.donVi = donVi;
        this.giaMua = giaMua;
        this.giaBan = giaBan;
    }

    public String getMa() {
        return ma;
    }

    public long getGiaBan() {
        return giaBan;
    }

    @Override
    public String toString() {
        return ten + " " + donVi + " " + giaMua + " " + giaBan;
    }
}

class HoaDon {
    private String ma;
    private KhachHang kh;
    private MatHang mh;
    private long soLuong, thanhTien;

    public HoaDon(int ma, KhachHang kh, MatHang mh, long soLuong) {
        this.ma = String.format("HD%03d", ma);
        this.kh = kh;
        this.mh = mh;
        this.soLuong = soLuong;
        this.thanhTien = mh.getGiaBan() * soLuong;
    }

    @Override
    public String toString() {
        return ma + " " + kh + " " + mh + " "
                + soLuong + " " + thanhTien;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc1 = new Scanner(new File("KH.in"));
        Scanner sc2 = new Scanner(new File("MH.in"));
        Scanner sc3 = new Scanner(new File("HD.in"));

        HashMap<String, KhachHang> mapKH = new HashMap<>();
        HashMap<String, MatHang> mapMH = new HashMap<>();
        ArrayList<HoaDon> arr = new ArrayList<>();

        int n = Integer.parseInt(sc1.nextLine());

        for (int i = 1; i <= n; ++i) {
            String ten = sc1.nextLine();
            String gioiTinh = sc1.nextLine();
            String ngaySinh = sc1.nextLine();
            String diaChi = sc1.nextLine();

            KhachHang kh = new KhachHang(i, ten, gioiTinh, ngaySinh, diaChi);
            mapKH.put(kh.getMa(), kh);
        }

        int m = Integer.parseInt(sc2.nextLine());

        for (int i = 1; i <= m; ++i) {
            String ten = sc2.nextLine();
            String donVi = sc2.nextLine();
            long giaMua = Long.parseLong(sc2.nextLine());
            long giaBan = Long.parseLong(sc2.nextLine());

            MatHang mh = new MatHang(i, ten, donVi, giaMua, giaBan);
            mapMH.put(mh.getMa(), mh);
        }

        int k = Integer.parseInt(sc3.nextLine());

        for (int i = 1; i <= k; ++i) {
            String maKH = sc3.next();
            String maMH = sc3.next();
            long soLuong = sc3.nextLong();

            arr.add(new HoaDon(i, mapKH.get(maKH), mapMH.get(maMH), soLuong));
        }

        for (HoaDon x : arr) {
            System.out.println(x);
        }

        sc1.close();
        sc2.close();
        sc3.close();
    }
}

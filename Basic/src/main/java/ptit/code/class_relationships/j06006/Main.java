package ptit.code.class_relationships.j06006;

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

    public long getGiaMua() {
        return giaMua;
    }

    public long getGiaBan() {
        return giaBan;
    }

    @Override
    public String toString() {
        return ten;
    }
}

class HoaDon implements Comparable<HoaDon> {
    private String ma;
    private KhachHang kh;
    private MatHang mh;
    private long soLuong, thanhTien, loiNhuan;

    public HoaDon(int ma, KhachHang kh, MatHang mh, long soLuong) {
        this.ma = String.format("HD%03d", ma);
        this.kh = kh;
        this.mh = mh;
        this.soLuong = soLuong;
        this.thanhTien = mh.getGiaBan() * soLuong;
        this.loiNhuan = (mh.getGiaBan() - mh.getGiaMua()) * soLuong;
    }

    @Override
    public int compareTo(HoaDon other) {
        return Long.compare(other.loiNhuan, this.loiNhuan);
    }

    @Override
    public String toString() {
        return ma + " " + kh + " " + mh + " "
                + soLuong + " " + thanhTien + " " + loiNhuan;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        HashMap<String, KhachHang> mapKH = new HashMap<>();
        HashMap<String, MatHang> mapMH = new HashMap<>();
        ArrayList<HoaDon> arr = new ArrayList<>();

        int n = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= n; ++i) {
            String ten = sc.nextLine();
            String gioiTinh = sc.nextLine();
            String ngaySinh = sc.nextLine();
            String diaChi = sc.nextLine();

            KhachHang kh = new KhachHang(i, ten, gioiTinh, ngaySinh, diaChi);
            mapKH.put(kh.getMa(), kh);
        }

        int m = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= m; ++i) {
            String ten = sc.nextLine();
            String donVi = sc.nextLine();
            long giaMua = Long.parseLong(sc.nextLine());
            long giaBan = Long.parseLong(sc.nextLine());

            MatHang mh = new MatHang(i, ten, donVi, giaMua, giaBan);
            mapMH.put(mh.getMa(), mh);
        }

        int k = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= k; ++i) {
            String maKH = sc.next();
            String maMH = sc.next();
            long soLuong = sc.nextLong();

            arr.add(new HoaDon(i, mapKH.get(maKH), mapMH.get(maMH), soLuong));
        }

        Collections.sort(arr);

        for (HoaDon x : arr) {
            System.out.println(x);
        }
    }
}


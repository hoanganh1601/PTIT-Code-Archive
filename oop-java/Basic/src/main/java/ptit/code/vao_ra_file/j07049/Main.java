package ptit.code.vao_ra_file.j07049;

import java.io.*;
import java.util.*;
import java.text.*;

class SanPham {
    private String ma, ten;
    private long giaBan;
    private int baoHanh;

    public SanPham(String ma, String ten, long giaBan, int baoHanh) {
        this.ma = ma;
        this.ten = ten;
        this.giaBan = giaBan;
        this.baoHanh = baoHanh;
    }

    public String getMa() {
        return ma;
    }

    public long getGiaBan() {
        return giaBan;
    }

    public int getBaoHanh() {
        return baoHanh;
    }
}

class KhachHang implements Comparable<KhachHang> {
    private static final SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy");

    private String ma, ten, diaChi, maSP;
    private long thanhTien;
    private Date ngayHetHan;

    public KhachHang(int id, String ten, String diaChi, SanPham sp, int soLuong, String ngayMua) throws ParseException {
        this.ma = String.format("KH%02d", id);
        this.ten = ten;
        this.diaChi = diaChi;
        this.maSP = sp.getMa();
        this.thanhTien = sp.getGiaBan() * soLuong;

        Calendar cal = Calendar.getInstance();
        cal.setTime(sdf.parse(ngayMua));
        cal.add(Calendar.MONTH, sp.getBaoHanh());

        this.ngayHetHan = cal.getTime();
    }

    @Override
    public int compareTo(KhachHang o) {
        int cmp = this.ngayHetHan.compareTo(o.ngayHetHan);

        if (cmp != 0) return cmp;

        return this.ma.compareTo(o.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + diaChi + " " + maSP + " " + thanhTien + " " + sdf.format(ngayHetHan);
    }
}

public class Main {
    public static void main(String[] args) throws IOException, ParseException {
        Scanner sc = new Scanner(new File("MUAHANG.in"));

        HashMap<String, SanPham> map = new HashMap<>();
        ArrayList<KhachHang> arr = new ArrayList<>();

        // Doc danh sach san pham
        int n = Integer.parseInt(sc.nextLine().trim());

        for (int i = 0; i < n; ++i) {
            SanPham sp = new SanPham(
                    sc.nextLine().trim(),
                    sc.nextLine().trim(),
                    Long.parseLong(sc.nextLine().trim()),
                    Integer.parseInt(sc.nextLine().trim())
            );

            map.put(sp.getMa(), sp);
        }

        // Doc danh sach khach hang
        int m = Integer.parseInt(sc.nextLine().trim());

        for (int i = 1; i <= m; ++i) {
            String ten = sc.nextLine().trim();
            String diaChi = sc.nextLine().trim();
            String maSP = sc.nextLine().trim();
            int soLuong = Integer.parseInt(sc.nextLine().trim());
            String ngayMua = sc.nextLine().trim();

            arr.add(new KhachHang(i, ten, diaChi, map.get(maSP), soLuong, ngayMua));
        }

        Collections.sort(arr);

        for (KhachHang x : arr) {
            System.out.println(x);
        }

        sc.close();
    }
}

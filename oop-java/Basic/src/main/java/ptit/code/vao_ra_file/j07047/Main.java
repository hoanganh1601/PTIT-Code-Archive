package ptit.code.vao_ra_file.j07047;

import java.io.*;
import java.util.*;
import java.text.*;
import java.math.*;

class LoaiPhong {
    private BigDecimal donGia, phiPhucVu;

    public LoaiPhong(String donGia, String phiPhucVu) {
        this.donGia = new BigDecimal(donGia);
        this.phiPhucVu = new BigDecimal(phiPhucVu);
    }

    public BigDecimal tinhTien(long soNgay) {
        long ngayTinhTien = Math.max(1, soNgay);

        int giam = 0;

        if (soNgay >= 30) giam = 6;
        else if (soNgay >= 20) giam = 4;
        else if (soNgay >= 10) giam = 2;

        BigDecimal tienPhong = donGia.multiply(BigDecimal.valueOf(ngayTinhTien));

        BigDecimal tong = tienPhong.add(tienPhong.multiply(phiPhucVu));

        return tong.multiply(BigDecimal.valueOf(100 - giam))
                .movePointLeft(2)
                .setScale(2, RoundingMode.HALF_UP);
    }
}

class KhachHang implements Comparable<KhachHang> {
    private String ma, ten, maPhong;
    private long soNgay;
    private BigDecimal thanhTien;

    public KhachHang(int id, String ten, String maPhong,
                     String ngayDen, String ngayDi, LoaiPhong phong) throws ParseException {
        this.ma = String.format("KH%02d", id);
        this.ten = ten;
        this.maPhong = maPhong;

        SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy");
        sdf.setTimeZone(TimeZone.getTimeZone("UTC"));

        Date start = sdf.parse(ngayDen);
        Date end = sdf.parse(ngayDi);

        this.soNgay = (end.getTime() - start.getTime()) / (1000L * 60 * 60 * 24);

        this.thanhTien = phong.tinhTien(soNgay);
    }

    @Override
    public int compareTo(KhachHang o) {
        return Long.compare(o.soNgay, this.soNgay);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + maPhong + " " + soNgay + " " + thanhTien;
    }
}

public class Main {
    public static void main(String[] args) throws IOException, ParseException {
        Scanner sc = new Scanner(new File("DATA.in"));

        HashMap<Character, LoaiPhong> map = new HashMap<>();
        ArrayList<KhachHang> arr = new ArrayList<>();

        // Doc danh sach loai phong
        int n = Integer.parseInt(sc.nextLine().trim());

        for (int i = 0; i < n; ++i) {
            String[] a = sc.nextLine().trim().split("\\s+");
            map.put(a[0].charAt(0), new LoaiPhong(a[2], a[3]));
        }

        // Doc danh sach khach hang
        int m = Integer.parseInt(sc.nextLine().trim());

        for (int i = 1; i <= m; ++i) {
            String ten = sc.nextLine().trim();
            String maPhong = sc.nextLine().trim();
            String ngayDen = sc.nextLine().trim();
            String ngayDi = sc.nextLine().trim();

            LoaiPhong phong = map.get(maPhong.charAt(2));

            arr.add(new KhachHang(i, ten, maPhong, ngayDen, ngayDi, phong));
        }

        Collections.sort(arr);

        for (KhachHang x : arr) {
            System.out.println(x);
        }

        sc.close();
    }
}

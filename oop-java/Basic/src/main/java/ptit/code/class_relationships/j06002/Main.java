package ptit.code.class_relationships.j06002;

import java.util.*;

class SanPham {
    private String ma, ten;
    private long gia1, gia2;

    public SanPham(String ma, String ten, long gia1, long gia2) {
        this.ma = ma;
        this.ten = ten;
        this.gia1 = gia1;
        this.gia2 = gia2;
    }

    public String getMa() {
        return ma;
    }

    public String getTen() {
        return ten;
    }

    public long getDonGia(char loai) {
        return loai == '1' ? gia1 : gia2;
    }
}

class HoaDon implements Comparable<HoaDon> {
    private String ma;
    private SanPham sp;
    private long soLuong, thanhTien, giamGia, phaiTra;

    public HoaDon(int id, String ma, SanPham sp, long soLuong) {
        this.ma = ma + String.format("-%03d", id);
        this.sp = sp;
        this.soLuong = soLuong;

        this.thanhTien = sp.getDonGia(ma.charAt(2)) * soLuong;
        this.giamGia = getGiamGia();
        this.phaiTra = thanhTien - giamGia;
    }

    private long getGiamGia() {
        if (soLuong >= 150) return thanhTien * 50 / 100;
        if (soLuong >= 100) return thanhTien * 30 / 100;
        if (soLuong >= 50) return thanhTien * 15 / 100;
        return 0;
    }

    @Override
    public int compareTo(HoaDon o) {
        return Long.compare(o.phaiTra, this.phaiTra);
    }

    @Override
    public String toString() {
        return ma + " " + sp.getTen() + " " + giamGia + " " + phaiTra;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        HashMap<String, SanPham> map = new HashMap<>();
        ArrayList<HoaDon> arr = new ArrayList<>();

        int n = Integer.parseInt(sc.nextLine());

        for (int i = 0; i < n; ++i) {
            SanPham sp = new SanPham(
                    sc.nextLine(),
                    sc.nextLine(),
                    Long.parseLong(sc.nextLine()),
                    Long.parseLong(sc.nextLine())
            );

            map.put(sp.getMa(), sp);
        }

        int m = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= m; ++i) {
            String ma = sc.next();
            long soLuong = sc.nextLong();

            SanPham sp = map.get(ma.substring(0, 2));

            arr.add(new HoaDon(i, ma, sp, soLuong));
        }

        Collections.sort(arr);

        for (HoaDon x : arr) {
            System.out.println(x);
        }
    }
}

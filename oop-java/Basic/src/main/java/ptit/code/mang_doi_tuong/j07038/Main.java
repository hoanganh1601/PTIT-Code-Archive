package ptit.code.mang_doi_tuong.j07038;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.*;

class SinhVien {
    private String ma, ten, lop, email;

    public SinhVien(String ma, String ten, String lop, String email) {
        this.ma = ma;
        this.ten = normalize(ten);
        this.lop = lop;
        this.email = email;
    }

    private String normalize(String ten) {
        String[] arr = ten.trim().split("\\s+");
        StringBuilder sb = new StringBuilder();

        for (String tmp : arr) {
            String res = Character.toUpperCase(tmp.charAt(0)) + tmp.substring(1).toLowerCase();
            sb.append(res).append(" ");
        }

        return sb.toString().trim();
    }

    public String getMa() {
        return ma;
    }

    public String getTen() {
        return ten;
    }

    public String getLop() {
        return lop;
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + lop;
    }
}

class DoanhNghiep {
    private String ma, ten;
    private long soSinhVien;

    public DoanhNghiep(String ma, String ten, long soSinhVien) {
        this.ma = ma;
        this.ten = ten;
        this.soSinhVien = soSinhVien;
    }

    public String getMa() {
        return ma;
    }

    public String getTen() {
        return ten;
    }

    public long getSoSinhVien() {
        return soSinhVien;
    }
}

class ThucTap implements Comparable<ThucTap> {
    private SinhVien sinhVien;
    private DoanhNghiep doanhNghiep;

    public ThucTap(SinhVien sinhVien, DoanhNghiep doanhNghiep) {
        this.sinhVien = sinhVien;
        this.doanhNghiep = doanhNghiep;
    }

    public String getDoanhNghiep() {
        return doanhNghiep.getMa();
    }

    @Override
    public int compareTo(ThucTap other) {
        return this.sinhVien.getMa().compareTo(other.sinhVien.getMa());
    }

    @Override
    public String toString() {
        return this.sinhVien.toString();
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc1 = new Scanner(new File("SINHVIEN.in"));
        int n = Integer.parseInt(sc1.nextLine());
        Map<String, SinhVien> map = new HashMap<>();
        for (int i = 1; i <= n; ++i) {
            String ma = sc1.nextLine(), ten = sc1.nextLine(), lop = sc1.nextLine(), email = sc1.nextLine();
            SinhVien sv = new SinhVien(ma, ten, lop, email);
            map.put(ma, sv);
        }
        sc1.close();

        Scanner sc2 = new Scanner(new File("DN.in"));
        int m = Integer.parseInt(sc2.nextLine());
        Map<String, DoanhNghiep> map1 = new HashMap<>();
        for (int i = 1; i <= m; ++i) {
            String ma = sc2.nextLine(), ten = sc2.nextLine();
            long soSinhVien = Long.parseLong(sc2.nextLine());

            map1.put(ma, new DoanhNghiep(ma, ten, soSinhVien));
        }
        sc2.close();

        Scanner sc3 = new Scanner(new File("THUCTAP.in"));
        int q = Integer.parseInt(sc3.nextLine());
        ArrayList<ThucTap> arr = new ArrayList<>();
        for (int i = 1; i <= q; ++i) {
            String ma = sc3.next(), dn = sc3.next();
            arr.add(new ThucTap(map.get(ma), map1.get(dn)));
        }

        Collections.sort(arr);

        sc3.nextLine(); // important
        int t = Integer.parseInt(sc3.nextLine());
        for (int i = 1; i <= t; ++i) {
            String ma = sc3.nextLine();

            DoanhNghiep dn = map1.get(ma);
            System.out.printf("DANH SACH THUC TAP TAI %s:\n", dn.getTen());

            int dem = 0;
            for (ThucTap tp : arr) {
                if(dem >= dn.getSoSinhVien()) break;

                if(tp.getDoanhNghiep().equals(ma)) {
                    System.out.println(tp);
                    ++dem;
                }
            }
        }
    }
}

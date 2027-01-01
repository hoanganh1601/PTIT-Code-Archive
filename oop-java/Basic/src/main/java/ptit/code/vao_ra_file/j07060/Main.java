package ptit.code.vao_ra_file.j07060;

import java.io.*;
import java.time.*;
import java.time.format.*;
import java.util.*;

class CaThi {
    private static final DateTimeFormatter FMT = DateTimeFormatter.ofPattern("dd/MM/yyyy HH:mm");

    private String ma, phong;
    private LocalDateTime thoiGian;

    public CaThi(int id, String ngay, String gio, String phong) {
        this.ma = String.format("C%03d", id);
        this.thoiGian = LocalDateTime.parse(ngay + " " + gio, FMT);
        this.phong = phong;
    }

    public String getMa() {
        return ma;
    }

    public LocalDateTime getThoiGian() {
        return thoiGian;
    }

    @Override
    public String toString() {
        return thoiGian.format(FMT) + " " + phong;
    }
}

class LichThi implements Comparable<LichThi> {
    private CaThi ca;
    private String tenMon, nhom;
    private int soSV;

    public LichThi(CaThi ca, String tenMon, String nhom, int soSV) {
        this.ca = ca;
        this.tenMon = tenMon;
        this.nhom = nhom;
        this.soSV = soSV;
    }

    @Override
    public int compareTo(LichThi other) {
        int cmp = ca.getThoiGian().compareTo(other.ca.getThoiGian());

        if (cmp != 0) return cmp;
        return ca.getMa().compareTo(other.ca.getMa());
    }

    @Override
    public String toString() {
        return ca + " " + tenMon + " " + nhom + " " + soSV;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        HashMap<String, String> monThi = new HashMap<>();
        HashMap<String, CaThi> caThi = new HashMap<>();
        ArrayList<LichThi> ds = new ArrayList<>();

        // Đọc file MONTHI.in
        Scanner sc1 = new Scanner(new File("MONTHI.in"));

        int n = Integer.parseInt(sc1.nextLine().trim());

        for (int i = 0; i < n; ++i) {
            String ma = sc1.nextLine().trim();
            String ten = sc1.nextLine().trim();
            sc1.nextLine();

            monThi.put(ma, ten);
        }

        sc1.close();

        // Đọc file CATHI.in
        Scanner sc2 = new Scanner(new File("CATHI.in"));

        int m = Integer.parseInt(sc2.nextLine().trim());

        for (int i = 1; i <= m; ++i) {
            String ngay = sc2.nextLine().trim();
            String gio = sc2.nextLine().trim();
            String phong = sc2.nextLine().trim();

            CaThi ca = new CaThi(i, ngay, gio, phong);
            caThi.put(ca.getMa(), ca);
        }

        sc2.close();

        // Đọc file LICHTHI.in
        Scanner sc3 = new Scanner(new File("LICHTHI.in"));

        int k = sc3.nextInt();

        for (int i = 0; i < k; ++i) {
            String maCa = sc3.next();
            String maMon = sc3.next();
            String nhom = sc3.next();
            int soSV = sc3.nextInt();

            ds.add(new LichThi(caThi.get(maCa), monThi.get(maMon), nhom, soSV));
        }

        sc3.close();

        Collections.sort(ds);

        for (LichThi lt : ds) {
            System.out.println(lt);
        }
    }
}

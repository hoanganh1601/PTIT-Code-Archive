package ptit.code.vao_ra_file.j07057;

import java.io.*;
import java.util.*;

class ThiSinh implements Comparable<ThiSinh> {
    private String ma, ten;
    private double tong;

    public ThiSinh(int id, String ten, double diem, String danToc, int kv) {
        this.ma = String.format("TS%02d", id);
        this.ten = chuanHoa(ten);
        this.tong = diem + uuTien(danToc, kv);
    }

    private String chuanHoa(String ten) {
        String[] a = ten.trim().toLowerCase(Locale.ROOT).split("\\s+");

        for (int i = 0; i < a.length; ++i) {
            a[i] = Character.toUpperCase(a[i].charAt(0))
                    + a[i].substring(1);
        }

        return String.join(" ", a);
    }

    private double uuTien(String danToc, int kv) {
        double diem = 0;

        if (kv == 1) diem += 1.5;
        else if (kv == 2) diem += 1;

        if (!danToc.equalsIgnoreCase("Kinh")) diem += 1.5;

        return diem;
    }

    private String trangThai() {
        return tong >= 20.5 ? "Do" : "Truot";
    }

    @Override
    public int compareTo(ThiSinh other) {
        int cmp = Double.compare(other.tong, this.tong);

        if (cmp != 0) return cmp;
        return this.ma.compareTo(other.ma);
    }

    @Override
    public String toString() {
        return String.format(Locale.US, "%s %s %.1f %s", ma, ten, tong, trangThai());
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("THISINH.in"));

        int n = Integer.parseInt(sc.nextLine().trim());
        ArrayList<ThiSinh> ds = new ArrayList<>();

        for (int i = 1; i <= n; ++i) {
            String ten = sc.nextLine();
            double diem = Double.parseDouble(sc.nextLine().trim());
            String danToc = sc.nextLine().trim();
            int kv = Integer.parseInt(sc.nextLine().trim());

            ds.add(new ThiSinh(i, ten, diem, danToc, kv));
        }

        sc.close();

        Collections.sort(ds);

        for (ThiSinh ts : ds) {
            System.out.println(ts);
        }
    }
}

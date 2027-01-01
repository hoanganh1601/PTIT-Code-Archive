package ptit.code.vao_ra_file.j07013;

import java.util.*;
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.io.*;

class SinhVien implements Serializable{
    String ma;
    String ten;
    String lop;
    Date ngaysinh;
    float gpa;

    public SinhVien(int id, String ten, String lop, String ns, float gpa) throws Exception {
        this.ma = String.format("B20DCCN%03d", id);
        this.ten = ten;
        this.lop = lop;
        this.ngaysinh = new SimpleDateFormat("dd/MM/yyyy").parse(ns);
        this.gpa = gpa;
    }

    public String toString() {
        SimpleDateFormat sdtf = new SimpleDateFormat("dd/MM/yyyy");
        sdtf.setTimeZone(TimeZone.getTimeZone("GMT+7"));
        DecimalFormat df = new DecimalFormat("0.00");
        return ma + " " + ten + " " + lop + " " + sdtf.format(ngaysinh) + " " + String.format("%.2f", gpa);
    }
}
public class Main {
    public static void main(String[] args) throws Exception {
        ObjectInputStream in = new ObjectInputStream(new FileInputStream("SV.in")) {
            @Override
            protected ObjectStreamClass readClassDescriptor() throws IOException, ClassNotFoundException {
                ObjectStreamClass d = super.readClassDescriptor();
                if(d.getName().endsWith("SinhVien")) return ObjectStreamClass.lookup(SinhVien.class);
                return d;
            }
        };

        ArrayList<SinhVien> alsv = (ArrayList<SinhVien>) in.readObject();
        for(SinhVien sv:alsv) {
            System.out.println(sv);
        }
    }
}
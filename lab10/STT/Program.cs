using System;

class Program
{
    private int data;

    public Program(int x)
    {
        data = x;
        Console.WriteLine("Constructor Called");
    }

    ~Program()
    {
        Console.WriteLine("Object Destroyed");
    }

    public void set_data(int x)
    {
        data = x;
    }

    public void show_data()
    {
        Console.WriteLine("Data = " + data);
    }

    static void Main(string[] args)
    {
        Program? obj = new Program(10);
        obj.show_data();
        obj.set_data(25);
        obj.show_data();
        obj = null;
        GC.Collect();
        GC.WaitForPendingFinalizers();
    }
}




// Code 1

// using System;
// using System.Threading;

// class Program
// {
//     private int data;
//     private static int counter = 0;

//     public Program()
//     {
//         counter++;
//         Console.WriteLine($"Constructor Called | Active Objects: {counter}");
//     }

//     ~Program()
//     {
//         counter--;
//         Console.WriteLine($"Object Destroyed | Active Objects: {counter}");
//     }

//     public void set_data(int x)
//     {
//         data = x;
//     }
//     public void show_data()
//     {
//         Console.WriteLine("Data = " + data);
//     }

//     static void Main(string[] args)
//     {
//         Program obj1 = new Program();
//         Program obj2 = new Program();
//         Program obj3 = new Program();

//         obj1.set_data(10);
//         obj2.set_data(20);
//         obj3.set_data(30);

//         obj1.show_data();
//         obj2.show_data();
//         obj3.show_data();

//         obj1 = null;
//         obj2 = null;
//         obj3 = null;

//         GC.Collect();
//         GC.WaitForPendingFinalizers();

//         Thread.Sleep(20000);
//     }
// }

// Final Code   

using System;

class Program
{
    private int data;
    private static int counter = 0;

    public Program()
    {
        counter++;
        Console.WriteLine($"Constructor Called | Active Objects: {counter}");
    }

    ~Program()
    {
        counter--;
        Console.WriteLine($"Object Destroyed | Active Objects: {counter}");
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
        CreateObjects();

        Console.WriteLine("\nForcing GC collection...");
        GC.Collect();
        GC.WaitForPendingFinalizers();

        Console.WriteLine("Press Enter to exit (to ensure GC finishes)...");
        Console.ReadLine();
    }

    static void CreateObjects()
    {
        Program? obj1 = new Program();
        Program? obj2 = new Program();
        Program? obj3 = new Program();

        obj1.set_data(10);
        obj2.set_data(20);
        obj3.set_data(30);

        obj1.show_data();
        obj2.show_data();
        obj3.show_data();
    }
}

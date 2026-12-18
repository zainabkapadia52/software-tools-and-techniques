# Lab 11: Events and Delegates in C# Windows Forms

A small Windows Forms app that demonstrates **custom events and delegates** in C#.

- A custom `ColorEventArgs` class and `ColorEventHandler` delegate carry the chosen colour to subscribers.
- One event (`ColorChangedEvent`) has **two subscribers**: one recolours the label, the other shows a notification. This shows multicast delegates.
- A second, parameterless event (`TextChangedEvent`) updates the label with the current date and time.
- Events are raised safely with `?.Invoke`.

The earlier version of the exercise (Part A) is kept, commented out, at the top of `Form1.cs`.

## Run it

Requires Windows and the .NET 8 SDK. Open `EventPlayground/EventPlayground.sln` in Visual Studio, or run:

```bash
cd EventPlayground
dotnet run
```

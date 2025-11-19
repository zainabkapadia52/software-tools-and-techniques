// first part- part A

// using System;
// using System.Collections.Generic;
// using System.ComponentModel;
// using System.Data;
// using System.Drawing;
// using System.Linq;
// using System.Text;
// using System.Threading.Tasks;
// using System.Windows.Forms;

// namespace EventPlayground
// {
//    public delegate void CustomEventHandler();
//    public partial class Form1 : Form
//    {
//        public event CustomEventHandler ColorChangedEvent;
//        public event CustomEventHandler TextChangedEvent;

//        public Form1()
//        {
//            InitializeComponent();
//            // connecting the events to the methods
//            this.ColorChangedEvent += UpdateLabelColor;
//            this.TextChangedEvent += UpdateLabelTime;
//        }

//        //buttons
//        private void btnChangeColor_Click(object sender, EventArgs e)
//        {
//             ColorChangedEvent?.Invoke();
//        }

//        private void btnChangeText_Click(object sender, EventArgs e)
//        {
//            TextChangedEvent?.Invoke();
//        }

//        //subscribers
//        private void UpdateLabelColor()
//        {
//            if (cmbColors.SelectedItem != null)
//            {
//                string selectedColor= cmbColors.SelectedItem.ToString();
//                if(selectedColor == "Red") lblMessage.ForeColor = Color.Red;
//                else if (selectedColor == "Green") lblMessage.ForeColor = Color.Green;
//                else if (selectedColor == "Blue") lblMessage.ForeColor = Color.Blue;
//            }
//            else
//            {
//                MessageBox.Show("Select a color.");
//            }
//        }

//        private void UpdateLabelTime()
//        {
//            lblMessage.Text = DateTime.Now.ToString("F");
//        }
//        private void Form1_Load(object sender, EventArgs e)
//        {
//        }
//    }
// }

//part B
using System;
using System.Drawing;
using System.Windows.Forms;

namespace EventPlayground
{
    public class ColorEventArgs : EventArgs
    {
        public string ColorName { get; }

        public ColorEventArgs(string colorName)
        {
            ColorName = colorName;
        }
    }
    public delegate void ColorEventHandler(object sender, ColorEventArgs e);    public delegate void SimpleEventHandler();
    public partial class Form1 : Form
    {
        public event ColorEventHandler ColorChangedEvent;
        public event SimpleEventHandler TextChangedEvent;

        public Form1()
        {
            InitializeComponent();
            this.ColorChangedEvent += UpdateLabelColor;
            this.ColorChangedEvent += ShowNotification;
            this.TextChangedEvent += UpdateLabelTime;
        }

        //buttons
        private void btnChangeColor_Click(object sender, EventArgs e)
        {
            if (cmbColors.SelectedItem != null)
            {
                string selectedColor = cmbColors.SelectedItem.ToString();
                ColorEventArgs args = new ColorEventArgs(selectedColor);
                ColorChangedEvent?.Invoke(this, args);
            }
            else
            {
                MessageBox.Show("Please select a color first.");
            }
        }

        private void btnChangeText_Click(object sender, EventArgs e)
        {
            TextChangedEvent?.Invoke();
        }
        // subscriber 1 for changing the label colour
        private void UpdateLabelColor(object sender, ColorEventArgs e)
        {
            // We use e.ColorName (passed from the button), not the ComboBox
            if (e.ColorName == "Red") lblMessage.ForeColor = Color.Red;
            else if (e.ColorName == "Green") lblMessage.ForeColor = Color.Green;
            else if (e.ColorName == "Blue") lblMessage.ForeColor = Color.Blue;
        }

        // subscriber 2 for notification 
        private void ShowNotification(object sender, ColorEventArgs e)
        {
            MessageBox.Show($"Selected color is: {e.ColorName}", "Event Notification");
        }

        // subscriber 3 for updating time 
        private void UpdateLabelTime()
        {
            lblMessage.Text = DateTime.Now.ToString("F");
        }
        private void cmbColors_Click(object sender, EventArgs e) { }
        private void lblMessage_Click(object sender, EventArgs e) { }
        private void Form1_Load(object sender, EventArgs e) { }
    }
}
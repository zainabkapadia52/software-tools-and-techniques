namespace EventPlayground
{
    partial class Form1
    {
        /// <summary>
        ///  Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        ///  Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        ///  Required method for Designer support - do not modify
        ///  the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            btnChangeColor = new Button();
            btnChangeText = new Button();
            lblMessage = new Label();
            cmbColors = new ComboBox();
            SuspendLayout();
            // 
            // btnChangeColor
            // 
            btnChangeColor.Font = new Font("Sitka Banner", 9F, FontStyle.Regular, GraphicsUnit.Point, 0);
            btnChangeColor.Location = new Point(35, 118);
            btnChangeColor.Name = "btnChangeColor";
            btnChangeColor.Size = new Size(108, 30);
            btnChangeColor.TabIndex = 0;
            btnChangeColor.Text = "Change Color";
            btnChangeColor.UseVisualStyleBackColor = true;
            btnChangeColor.Click += btnChangeColor_Click;
            // 
            // btnChangeText
            // 
            btnChangeText.Font = new Font("Sitka Banner", 9F, FontStyle.Regular, GraphicsUnit.Point, 0);
            btnChangeText.Location = new Point(171, 118);
            btnChangeText.Name = "btnChangeText";
            btnChangeText.Size = new Size(113, 30);
            btnChangeText.TabIndex = 1;
            btnChangeText.Text = "Change Time";
            btnChangeText.UseVisualStyleBackColor = true;
            btnChangeText.Click += btnChangeText_Click;
            // 
            // lblMessage
            // 
            lblMessage.AutoSize = true;
            lblMessage.Font = new Font("Sitka Banner", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            lblMessage.Location = new Point(373, 293);
            lblMessage.Name = "lblMessage";
            lblMessage.Size = new Size(123, 18);
            lblMessage.TabIndex = 2;
            lblMessage.Text = "Welcome to Events Lab";
            lblMessage.Click += lblMessage_Click;
            // 
            // cmbColors
            // 
            cmbColors.Font = new Font("Sitka Banner", 9F, FontStyle.Regular, GraphicsUnit.Point, 0);
            cmbColors.FormattingEnabled = true;
            cmbColors.Items.AddRange(new object[] { "Red", "Green", "Blue" });
            cmbColors.Location = new Point(312, 115);
            cmbColors.Name = "cmbColors";
            cmbColors.Size = new Size(121, 26);
            cmbColors.TabIndex = 3;
            cmbColors.Text = "cmbColors";
            cmbColors.Click += cmbColors_Click;
            // 
            // Form1
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            ClientSize = new Size(800, 450);
            Controls.Add(cmbColors);
            Controls.Add(lblMessage);
            Controls.Add(btnChangeText);
            Controls.Add(btnChangeColor);
            Name = "Form1";
            Text = "Form1";
            Load += Form1_Load;
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Button btnChangeColor;
        private Button btnChangeText;
        private Label lblMessage;
        private ComboBox cmbColors;
    }
}

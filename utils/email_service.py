import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_appointment_email(to_email: str, doctor_name: str, date_str: str, time_str: str, notes: str = "") -> tuple[bool, str]:
    """
    Send an email notification for a scheduled medical appointment using SMTP.
    Returns (success: bool, message: str).
    """
    if not to_email:
        return False, "No recipient email address provided."
        
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER", "")
    smtp_password = os.getenv("SMTP_PASSWORD", "")
    sender_email = os.getenv("SENDER_EMAIL", smtp_user or "noreply@aihealth.com")

    if not smtp_user or not smtp_password:
        # Simulation mode when SMTP credentials are not explicitly set
        log_msg = f"[SIMULATION MODE] Email notification queued for {to_email}: Appointment with Dr. {doctor_name} on {date_str} at {time_str}."
        print(log_msg)
        return True, log_msg

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"🩺 Appointment Reminder: Dr. {doctor_name}"
        msg["From"] = sender_email
        msg["To"] = to_email

        body_text = f"""Hello,

This is a reminder for your upcoming medical appointment scheduled with AI Smart Healthcare Assistant.

Doctor: Dr. {doctor_name}
Date: {date_str}
Time: {time_str}
Notes: {notes if notes else 'N/A'}

Please arrive 10 minutes prior to your scheduled time.

Best regards,
AI Smart Healthcare Team
"""

        body_html = f"""
        <html>
          <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
            <div style="background: linear-gradient(135deg, #1E3A8A, #10B981); color: white; padding: 20px; text-align: center; border-radius: 8px 8px 0 0;">
              <h2>🩺 AI Smart Healthcare Appointment</h2>
            </div>
            <div style="padding: 20px; border: 1px solid #e5e7eb; border-top: none; border-radius: 0 0 8px 8px;">
              <p>Hello,</p>
              <p>Your medical appointment has been scheduled successfully:</p>
              <table style="width: 100%; border-collapse: collapse; margin: 15px 0;">
                <tr><td style="padding: 8px; font-weight: bold; width: 120px;">Doctor:</td><td style="padding: 8px;">Dr. {doctor_name}</td></tr>
                <tr style="background-color: #f9fafb;"><td style="padding: 8px; font-weight: bold;">Date:</td><td style="padding: 8px;">{date_str}</td></tr>
                <tr><td style="padding: 8px; font-weight: bold;">Time:</td><td style="padding: 8px;">{time_str}</td></tr>
                <tr style="background-color: #f9fafb;"><td style="padding: 8px; font-weight: bold;">Notes:</td><td style="padding: 8px;">{notes if notes else 'N/A'}</td></tr>
              </table>
              <p style="font-size: 0.9em; color: #6b7280;">⚠️ This is an automated reminder. Please contact your health provider directly for cancellations or changes.</p>
            </div>
          </body>
        </html>
        """

        msg.attach(MIMEText(body_text, "plain"))
        msg.attach(MIMEText(body_html, "html"))

        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)
            server.sendmail(sender_email, to_email, msg.as_string())

        return True, f"Appointment confirmation email sent to {to_email}."
    except Exception as e:
        error_msg = f"Failed to send email: {str(e)}"
        print(error_msg)
        return False, error_msg

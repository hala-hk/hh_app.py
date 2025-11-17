if st.session_state.discount_applied:
            discount_amount = total_price * 0.20
            final_price = total_price - discount_amount
            
            st.markdown(f"""
            <div class="discount-box">
            <h3>🎉 تم تطبيق الخصم!</h3>
            السعر الأصلي: {total_price:.2f} د.أ<br>
            خصم 20%: -{discount_amount:.2f} د.أ<br>
            <h2>السعر النهائي: {final_price:.2f} د.أ</h2>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.info("لم تفز بالخصم هذه المرة، لكن يمكنك الاستمرار بالطلب")
    
    st.divider()
    
    # زر التأكيد النهائي
    if st.button("✅ تأكيد الطلب", key="order_button", use_container_width=True):
        if name and phone and address and st.session_state.game_played:
            
            final_amount = total_price
            discount_info = ""
            
            if st.session_state.discount_applied:
                final_amount = total_price * 0.80
                discount_info = f"\n✨ تم تطبيق خصم 20%: -{total_price * 0.20:.2f} د.أ"
            
            st.balloons()
            st.success(f"""
            ✅ تم استقبال طلبك بنجاح!
            
            📋 تفاصيل الطلب:
            - الاسم: {name}
            - الهاتف: {phone}
            - الطبق: {item} × {quantity}
            - السعر الأصلي: {total_price:.2f} د.أ{discount_info}
            - السعر النهائي: {final_amount:.2f} د.أ
            - طريقة التوصيل: {delivery_type}
            - ملاحظات: {special_requests if special_requests else "بدون ملاحظات"}
            
            ⏱️ سيتم توصيل طلبك خلال 30-45 دقيقة 🚀
            شكراً لاختيارك مطعم الذوق الشرقي!
            """)
        elif not st.session_state.game_played:
            st.error("⚠️ من فضلك العب اللعبة أولاً قبل تأكيد الطلب!")
        else:
            st.error("⚠️ من فضلك ملأ جميع الحقول المطلوبة (الاسم، الهاتف، العنوان)")

# ========== صفحة التواصل ==========
elif page == "📞 التواصل":
    st.header("📞 تواصل معنا")
    
    st.markdown("""
    <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                padding: 60px; border-radius: 10px; text-align: center; color: white;'>
    <h2>📞 نحن هنا لخدمتك</h2>
    <p>تواصل معنا بسهولة وسرعة</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="highlight-box">
        <h3>📍 معلومات الاتصال</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        📱 الهاتف: +962 123 456 789
        
        📧 البريد الإلكتروني: info@restaurant.com
        
        🕐 ساعات العمل:
        - السبت - الخميس: 11 ص - 11 م
        - الجمعة: 1 ظ - 11 م
        
        📌 العنوان: 
        شارع النيل الرئيسي
        
        🗺 الخدمات:
        - توصيل سريع
        - استلام من المطعم
        - حفلات وطلبات خاصة
        """)
    
    with col2:
        st.markdown("""
        <div class="highlight-box">
        <h3>💬 أرسل رسالتك</h3>
        </div>
        """, unsafe_allow_html=True)
        
        contact_name = st.text_input("👤 اسمك")
        email = st.text_input("📧 بريدك الإلكتروني")
        subject = st.text_input("📌 الموضوع")
        message = st.text_area("💬 رسالتك")
        
        if st.button("📤 إرسال الرسالة", use_container_width=True):
            if contact_name and email and subject and message:
                st.success("""
                ✅ شكراً لتواصلك معنا!
                
                📧 تم استقبال رسالتك بنجاح
                سنرد عليك في أقرب وقت ممكن
                """)
            else:
                st.error("⚠️ من فضلك ملأ جميع الحقول")
    
    st.divider()
    
    # تقييمات العملاء
    st.subheader("⭐️ تقييمات العملاء")
    review_col1, review_col2, review_col3 = st.columns(3)with review_col1:
        st.markdown("""
        أحمد محمد
        ⭐️⭐️⭐️⭐️⭐️
        
        "طعام لذيذ جداً وتوصيل سريع! 
        ممتاز وسأطلب منهم مجدداً"
        """)
    
    with review_col2:
        st.markdown("""
        فاطمة علي
        ⭐️⭐️⭐️⭐️⭐️
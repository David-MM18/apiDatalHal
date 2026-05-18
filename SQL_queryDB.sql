--
-- PostgreSQL database dump
--

\restrict nb6E3PMZaSqnFsWmN0wkRja9ghbaeFll2sgwonSmpTEjqzGEZCcewGIpRDIntkM

-- Dumped from database version 17.0 (Debian 17.0-1.pgdg120+1)
-- Dumped by pg_dump version 18.0

-- Started on 2025-11-18 17:34:02

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 263 (class 1259 OID 34732)
-- Name: account_payable; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.account_payable (
    id bigint NOT NULL,
    date_create date NOT NULL,
    date_pay date,
    id_payment_method bigint,
    id_supplier bigint NOT NULL,
    quantity_product bigint,
    description character varying(150),
    total double precision NOT NULL,
    state boolean DEFAULT false NOT NULL
);


ALTER TABLE public.account_payable OWNER TO postgres;

--
-- TOC entry 265 (class 1259 OID 34740)
-- Name: account_payable_detail; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.account_payable_detail (
    id bigint NOT NULL,
    id_product character varying(150) NOT NULL,
    id_account_payable bigint NOT NULL,
    quantity_ double precision NOT NULL,
    amount double precision NOT NULL
);


ALTER TABLE public.account_payable_detail OWNER TO postgres;

--
-- TOC entry 264 (class 1259 OID 34739)
-- Name: account_payable_detail_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.account_payable_detail_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.account_payable_detail_id_seq OWNER TO postgres;

--
-- TOC entry 3589 (class 0 OID 0)
-- Dependencies: 264
-- Name: account_payable_detail_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.account_payable_detail_id_seq OWNED BY public.account_payable_detail.id;


--
-- TOC entry 262 (class 1259 OID 34731)
-- Name: account_payable_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.account_payable_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.account_payable_id_seq OWNER TO postgres;

--
-- TOC entry 3590 (class 0 OID 0)
-- Dependencies: 262
-- Name: account_payable_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.account_payable_id_seq OWNED BY public.account_payable.id;


--
-- TOC entry 248 (class 1259 OID 34670)
-- Name: category_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.category_table (
    id bigint NOT NULL,
    category character varying(100) NOT NULL
);


ALTER TABLE public.category_table OWNER TO postgres;

--
-- TOC entry 247 (class 1259 OID 34669)
-- Name: category_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.category_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.category_table_id_seq OWNER TO postgres;

--
-- TOC entry 3591 (class 0 OID 0)
-- Dependencies: 247
-- Name: category_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.category_table_id_seq OWNED BY public.category_table.id;


--
-- TOC entry 252 (class 1259 OID 34687)
-- Name: client_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.client_table (
    id bigint NOT NULL,
    name character varying(150) NOT NULL,
    address character varying(150),
    phone character varying(30),
    id_client_type bigint NOT NULL
);


ALTER TABLE public.client_table OWNER TO postgres;

--
-- TOC entry 251 (class 1259 OID 34686)
-- Name: client_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.client_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.client_table_id_seq OWNER TO postgres;

--
-- TOC entry 3592 (class 0 OID 0)
-- Dependencies: 251
-- Name: client_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.client_table_id_seq OWNED BY public.client_table.id;


--
-- TOC entry 250 (class 1259 OID 34679)
-- Name: client_type_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.client_type_table (
    id bigint NOT NULL,
    name character varying(150) NOT NULL,
    state boolean DEFAULT true NOT NULL
);


ALTER TABLE public.client_type_table OWNER TO postgres;

--
-- TOC entry 249 (class 1259 OID 34678)
-- Name: client_type_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.client_type_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.client_type_table_id_seq OWNER TO postgres;

--
-- TOC entry 3593 (class 0 OID 0)
-- Dependencies: 249
-- Name: client_type_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.client_type_table_id_seq OWNED BY public.client_type_table.id;


--
-- TOC entry 267 (class 1259 OID 34747)
-- Name: group_supplier_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.group_supplier_table (
    id bigint NOT NULL,
    id_supplier bigint NOT NULL,
    id_category bigint NOT NULL
);


ALTER TABLE public.group_supplier_table OWNER TO postgres;

--
-- TOC entry 266 (class 1259 OID 34746)
-- Name: group_supplier_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.group_supplier_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.group_supplier_table_id_seq OWNER TO postgres;

--
-- TOC entry 3594 (class 0 OID 0)
-- Dependencies: 266
-- Name: group_supplier_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.group_supplier_table_id_seq OWNED BY public.group_supplier_table.id;


--
-- TOC entry 261 (class 1259 OID 34725)
-- Name: invoice_detail; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.invoice_detail (
    id bigint NOT NULL,
    id_product character varying(150) NOT NULL,
    quantity double precision NOT NULL,
    amount double precision NOT NULL,
    id_invoice bigint NOT NULL
);


ALTER TABLE public.invoice_detail OWNER TO postgres;

--
-- TOC entry 260 (class 1259 OID 34724)
-- Name: invoice_detail_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.invoice_detail_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.invoice_detail_id_seq OWNER TO postgres;

--
-- TOC entry 3595 (class 0 OID 0)
-- Dependencies: 260
-- Name: invoice_detail_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.invoice_detail_id_seq OWNED BY public.invoice_detail.id;


--
-- TOC entry 259 (class 1259 OID 34718)
-- Name: invoice_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.invoice_table (
    id bigint NOT NULL,
    id_client bigint NOT NULL,
    date_create date NOT NULL,
    date_modify date,
    id_payment_method bigint NOT NULL,
    total double precision NOT NULL,
    id_user bigint NOT NULL
);


ALTER TABLE public.invoice_table OWNER TO postgres;

--
-- TOC entry 258 (class 1259 OID 34717)
-- Name: invoice_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.invoice_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.invoice_table_id_seq OWNER TO postgres;

--
-- TOC entry 3596 (class 0 OID 0)
-- Dependencies: 258
-- Name: invoice_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.invoice_table_id_seq OWNED BY public.invoice_table.id;


--
-- TOC entry 244 (class 1259 OID 34650)
-- Name: payment_method_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.payment_method_table (
    id bigint NOT NULL,
    name character varying(150) NOT NULL
);


ALTER TABLE public.payment_method_table OWNER TO postgres;

--
-- TOC entry 243 (class 1259 OID 34649)
-- Name: payment_method_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.payment_method_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.payment_method_table_id_seq OWNER TO postgres;

--
-- TOC entry 3597 (class 0 OID 0)
-- Dependencies: 243
-- Name: payment_method_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.payment_method_table_id_seq OWNED BY public.payment_method_table.id;


--
-- TOC entry 254 (class 1259 OID 34694)
-- Name: position_employee; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.position_employee (
    id bigint NOT NULL,
    "position" character varying(100) NOT NULL
);


ALTER TABLE public.position_employee OWNER TO postgres;

--
-- TOC entry 253 (class 1259 OID 34693)
-- Name: position_employee_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.position_employee_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.position_employee_id_seq OWNER TO postgres;

--
-- TOC entry 3598 (class 0 OID 0)
-- Dependencies: 253
-- Name: position_employee_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.position_employee_id_seq OWNED BY public.position_employee.id;


--
-- TOC entry 269 (class 1259 OID 34756)
-- Name: product_list_supplier_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.product_list_supplier_table (
    id bigint NOT NULL,
    id_supplier bigint NOT NULL,
    id_product character varying(150) NOT NULL,
    id_category bigint NOT NULL,
    price double precision NOT NULL
);


ALTER TABLE public.product_list_supplier_table OWNER TO postgres;

--
-- TOC entry 268 (class 1259 OID 34755)
-- Name: product_list_supplier_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.product_list_supplier_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.product_list_supplier_table_id_seq OWNER TO postgres;

--
-- TOC entry 3599 (class 0 OID 0)
-- Dependencies: 268
-- Name: product_list_supplier_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.product_list_supplier_table_id_seq OWNED BY public.product_list_supplier_table.id;


--
-- TOC entry 257 (class 1259 OID 34711)
-- Name: products_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.products_table (
    id character varying(150) NOT NULL,
    product character varying(250) NOT NULL,
    price double precision DEFAULT 0,
    stock bigint DEFAULT 0,
    id_category bigint NOT NULL,
    id_supplier bigint NOT NULL,
    in_stock boolean DEFAULT false,
    last_supply_date date
);


ALTER TABLE public.products_table OWNER TO postgres;

--
-- TOC entry 271 (class 1259 OID 43100)
-- Name: supplier_column_mapping; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.supplier_column_mapping (
    id integer NOT NULL,
    proveedor_id integer NOT NULL,
    columna_archivo character varying(100) NOT NULL,
    columna_sistema character varying(100) NOT NULL,
    confirmation_count integer DEFAULT 0 NOT NULL
);


ALTER TABLE public.supplier_column_mapping OWNER TO postgres;

--
-- TOC entry 3600 (class 0 OID 0)
-- Dependencies: 271
-- Name: TABLE supplier_column_mapping; Type: COMMENT; Schema: public; Owner: postgres
--

COMMENT ON TABLE public.supplier_column_mapping IS 'Tabla de configuración para el mapeo dinámico de columnas de archivos de proveedores.';


--
-- TOC entry 270 (class 1259 OID 43099)
-- Name: supplier_column_mapping_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.supplier_column_mapping_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.supplier_column_mapping_id_seq OWNER TO postgres;

--
-- TOC entry 3601 (class 0 OID 0)
-- Dependencies: 270
-- Name: supplier_column_mapping_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.supplier_column_mapping_id_seq OWNED BY public.supplier_column_mapping.id;


--
-- TOC entry 246 (class 1259 OID 34659)
-- Name: supplier_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.supplier_table (
    id bigint NOT NULL,
    supplier character varying(250) NOT NULL,
    phone_number character varying(50) NOT NULL,
    email character varying(150) NOT NULL,
    address character varying(250),
    description character varying(250),
    registration_date date,
    state boolean DEFAULT true NOT NULL
);


ALTER TABLE public.supplier_table OWNER TO postgres;

--
-- TOC entry 245 (class 1259 OID 34658)
-- Name: supplier_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.supplier_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.supplier_table_id_seq OWNER TO postgres;

--
-- TOC entry 3602 (class 0 OID 0)
-- Dependencies: 245
-- Name: supplier_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.supplier_table_id_seq OWNED BY public.supplier_table.id;


--
-- TOC entry 256 (class 1259 OID 34703)
-- Name: user_table; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.user_table (
    id bigint NOT NULL,
    name character varying(100) NOT NULL,
    password character varying(150) NOT NULL,
    email character varying(150) NOT NULL,
    id_position bigint NOT NULL,
    last_login timestamp with time zone,
    is_superuser boolean DEFAULT false NOT NULL,
    is_staff boolean DEFAULT false NOT NULL,
    is_active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.user_table OWNER TO postgres;

--
-- TOC entry 255 (class 1259 OID 34702)
-- Name: user_table_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.user_table_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.user_table_id_seq OWNER TO postgres;

--
-- TOC entry 3603 (class 0 OID 0)
-- Dependencies: 255
-- Name: user_table_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.user_table_id_seq OWNED BY public.user_table.id;


--
-- TOC entry 3340 (class 2604 OID 34735)
-- Name: account_payable id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable ALTER COLUMN id SET DEFAULT nextval('public.account_payable_id_seq'::regclass);


--
-- TOC entry 3342 (class 2604 OID 34743)
-- Name: account_payable_detail id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable_detail ALTER COLUMN id SET DEFAULT nextval('public.account_payable_detail_id_seq'::regclass);


--
-- TOC entry 3326 (class 2604 OID 34673)
-- Name: category_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.category_table ALTER COLUMN id SET DEFAULT nextval('public.category_table_id_seq'::regclass);


--
-- TOC entry 3329 (class 2604 OID 34690)
-- Name: client_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client_table ALTER COLUMN id SET DEFAULT nextval('public.client_table_id_seq'::regclass);


--
-- TOC entry 3327 (class 2604 OID 34682)
-- Name: client_type_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client_type_table ALTER COLUMN id SET DEFAULT nextval('public.client_type_table_id_seq'::regclass);


--
-- TOC entry 3343 (class 2604 OID 34750)
-- Name: group_supplier_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.group_supplier_table ALTER COLUMN id SET DEFAULT nextval('public.group_supplier_table_id_seq'::regclass);


--
-- TOC entry 3339 (class 2604 OID 34728)
-- Name: invoice_detail id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_detail ALTER COLUMN id SET DEFAULT nextval('public.invoice_detail_id_seq'::regclass);


--
-- TOC entry 3338 (class 2604 OID 34721)
-- Name: invoice_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_table ALTER COLUMN id SET DEFAULT nextval('public.invoice_table_id_seq'::regclass);


--
-- TOC entry 3323 (class 2604 OID 34653)
-- Name: payment_method_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.payment_method_table ALTER COLUMN id SET DEFAULT nextval('public.payment_method_table_id_seq'::regclass);


--
-- TOC entry 3330 (class 2604 OID 34697)
-- Name: position_employee id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.position_employee ALTER COLUMN id SET DEFAULT nextval('public.position_employee_id_seq'::regclass);


--
-- TOC entry 3344 (class 2604 OID 34759)
-- Name: product_list_supplier_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.product_list_supplier_table ALTER COLUMN id SET DEFAULT nextval('public.product_list_supplier_table_id_seq'::regclass);


--
-- TOC entry 3345 (class 2604 OID 43103)
-- Name: supplier_column_mapping id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.supplier_column_mapping ALTER COLUMN id SET DEFAULT nextval('public.supplier_column_mapping_id_seq'::regclass);


--
-- TOC entry 3324 (class 2604 OID 34662)
-- Name: supplier_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.supplier_table ALTER COLUMN id SET DEFAULT nextval('public.supplier_table_id_seq'::regclass);


--
-- TOC entry 3331 (class 2604 OID 34706)
-- Name: user_table id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_table ALTER COLUMN id SET DEFAULT nextval('public.user_table_id_seq'::regclass);


--
-- TOC entry 3380 (class 2606 OID 34745)
-- Name: account_payable_detail account_payable_detail_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable_detail
    ADD CONSTRAINT account_payable_detail_pkey PRIMARY KEY (id);


--
-- TOC entry 3378 (class 2606 OID 34738)
-- Name: account_payable account_payable_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable
    ADD CONSTRAINT account_payable_pkey PRIMARY KEY (id);


--
-- TOC entry 3356 (class 2606 OID 34677)
-- Name: category_table category_table_category_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.category_table
    ADD CONSTRAINT category_table_category_key UNIQUE (category);


--
-- TOC entry 3358 (class 2606 OID 34675)
-- Name: category_table category_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.category_table
    ADD CONSTRAINT category_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3362 (class 2606 OID 34692)
-- Name: client_table client_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client_table
    ADD CONSTRAINT client_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3360 (class 2606 OID 34685)
-- Name: client_type_table client_type_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client_type_table
    ADD CONSTRAINT client_type_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3382 (class 2606 OID 34752)
-- Name: group_supplier_table group_supplier_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.group_supplier_table
    ADD CONSTRAINT group_supplier_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3376 (class 2606 OID 34730)
-- Name: invoice_detail invoice_detail_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_detail
    ADD CONSTRAINT invoice_detail_pkey PRIMARY KEY (id);


--
-- TOC entry 3374 (class 2606 OID 34723)
-- Name: invoice_table invoice_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_table
    ADD CONSTRAINT invoice_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3348 (class 2606 OID 34657)
-- Name: payment_method_table payment_method_table_name_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.payment_method_table
    ADD CONSTRAINT payment_method_table_name_key UNIQUE (name);


--
-- TOC entry 3350 (class 2606 OID 34655)
-- Name: payment_method_table payment_method_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.payment_method_table
    ADD CONSTRAINT payment_method_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3364 (class 2606 OID 34699)
-- Name: position_employee position_employee_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.position_employee
    ADD CONSTRAINT position_employee_pkey PRIMARY KEY (id);


--
-- TOC entry 3366 (class 2606 OID 34701)
-- Name: position_employee position_employee_position_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.position_employee
    ADD CONSTRAINT position_employee_position_key UNIQUE ("position");


--
-- TOC entry 3386 (class 2606 OID 34761)
-- Name: product_list_supplier_table product_list_supplier_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.product_list_supplier_table
    ADD CONSTRAINT product_list_supplier_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3372 (class 2606 OID 34716)
-- Name: products_table products_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.products_table
    ADD CONSTRAINT products_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3388 (class 2606 OID 43105)
-- Name: supplier_column_mapping supplier_column_mapping_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.supplier_column_mapping
    ADD CONSTRAINT supplier_column_mapping_pkey PRIMARY KEY (id);


--
-- TOC entry 3390 (class 2606 OID 43107)
-- Name: supplier_column_mapping supplier_column_mapping_proveedor_id_columna_archivo_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.supplier_column_mapping
    ADD CONSTRAINT supplier_column_mapping_proveedor_id_columna_archivo_key UNIQUE (proveedor_id, columna_archivo);


--
-- TOC entry 3352 (class 2606 OID 34668)
-- Name: supplier_table supplier_table_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.supplier_table
    ADD CONSTRAINT supplier_table_email_key UNIQUE (email);


--
-- TOC entry 3354 (class 2606 OID 34666)
-- Name: supplier_table supplier_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.supplier_table
    ADD CONSTRAINT supplier_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3384 (class 2606 OID 34754)
-- Name: group_supplier_table uk_group_supplier; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.group_supplier_table
    ADD CONSTRAINT uk_group_supplier UNIQUE (id_supplier, id_category);


--
-- TOC entry 3368 (class 2606 OID 34710)
-- Name: user_table user_table_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_table
    ADD CONSTRAINT user_table_email_key UNIQUE (email);


--
-- TOC entry 3370 (class 2606 OID 34708)
-- Name: user_table user_table_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_table
    ADD CONSTRAINT user_table_pkey PRIMARY KEY (id);


--
-- TOC entry 3402 (class 2606 OID 34822)
-- Name: account_payable_detail fk_account__reference_products_2; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable_detail
    ADD CONSTRAINT fk_account__reference_products_2 FOREIGN KEY (id_product) REFERENCES public.products_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3406 (class 2606 OID 34847)
-- Name: product_list_supplier_table fk_product__relation__category; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.product_list_supplier_table
    ADD CONSTRAINT fk_product__relation__category FOREIGN KEY (id_category) REFERENCES public.category_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3407 (class 2606 OID 34842)
-- Name: product_list_supplier_table fk_product__relation__products; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.product_list_supplier_table
    ADD CONSTRAINT fk_product__relation__products FOREIGN KEY (id_product) REFERENCES public.products_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3408 (class 2606 OID 34837)
-- Name: product_list_supplier_table fk_product__relation__supplier; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.product_list_supplier_table
    ADD CONSTRAINT fk_product__relation__supplier FOREIGN KEY (id_supplier) REFERENCES public.supplier_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3400 (class 2606 OID 34807)
-- Name: account_payable reference_account_supplier; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable
    ADD CONSTRAINT reference_account_supplier FOREIGN KEY (id_supplier) REFERENCES public.supplier_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3391 (class 2606 OID 34762)
-- Name: client_table reference_client_type; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.client_table
    ADD CONSTRAINT reference_client_type FOREIGN KEY (id_client_type) REFERENCES public.client_type_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3403 (class 2606 OID 34817)
-- Name: account_payable_detail reference_detail; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable_detail
    ADD CONSTRAINT reference_detail FOREIGN KEY (id_account_payable) REFERENCES public.account_payable(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3404 (class 2606 OID 34832)
-- Name: group_supplier_table reference_group_category; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.group_supplier_table
    ADD CONSTRAINT reference_group_category FOREIGN KEY (id_category) REFERENCES public.category_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3395 (class 2606 OID 34782)
-- Name: invoice_table reference_invoice_client; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_table
    ADD CONSTRAINT reference_invoice_client FOREIGN KEY (id_client) REFERENCES public.client_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3398 (class 2606 OID 34797)
-- Name: invoice_detail reference_invoice_detail; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_detail
    ADD CONSTRAINT reference_invoice_detail FOREIGN KEY (id_invoice) REFERENCES public.invoice_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3399 (class 2606 OID 34802)
-- Name: invoice_detail reference_invoice_detail_product; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_detail
    ADD CONSTRAINT reference_invoice_detail_product FOREIGN KEY (id_product) REFERENCES public.products_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3396 (class 2606 OID 34787)
-- Name: invoice_table reference_invoice_payment_method; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_table
    ADD CONSTRAINT reference_invoice_payment_method FOREIGN KEY (id_payment_method) REFERENCES public.payment_method_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3397 (class 2606 OID 34792)
-- Name: invoice_table reference_invoice_user; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.invoice_table
    ADD CONSTRAINT reference_invoice_user FOREIGN KEY (id_user) REFERENCES public.user_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3401 (class 2606 OID 34812)
-- Name: account_payable reference_payment_method; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.account_payable
    ADD CONSTRAINT reference_payment_method FOREIGN KEY (id_payment_method) REFERENCES public.payment_method_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3393 (class 2606 OID 34772)
-- Name: products_table reference_product_category; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.products_table
    ADD CONSTRAINT reference_product_category FOREIGN KEY (id_category) REFERENCES public.category_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3405 (class 2606 OID 34827)
-- Name: group_supplier_table reference_supplier_group_table; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.group_supplier_table
    ADD CONSTRAINT reference_supplier_group_table FOREIGN KEY (id_supplier) REFERENCES public.supplier_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3394 (class 2606 OID 34777)
-- Name: products_table reference_supplier_product; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.products_table
    ADD CONSTRAINT reference_supplier_product FOREIGN KEY (id_supplier) REFERENCES public.supplier_table(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3392 (class 2606 OID 34767)
-- Name: user_table reference_user_position; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.user_table
    ADD CONSTRAINT reference_user_position FOREIGN KEY (id_position) REFERENCES public.position_employee(id) ON UPDATE RESTRICT ON DELETE RESTRICT;


--
-- TOC entry 3409 (class 2606 OID 43108)
-- Name: supplier_column_mapping supplier_column_mapping_proveedor_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.supplier_column_mapping
    ADD CONSTRAINT supplier_column_mapping_proveedor_id_fkey FOREIGN KEY (proveedor_id) REFERENCES public.supplier_table(id) ON DELETE CASCADE;


-- Completed on 2025-11-18 17:34:03

--
-- PostgreSQL database dump complete
--

\unrestrict nb6E3PMZaSqnFsWmN0wkRja9ghbaeFll2sgwonSmpTEjqzGEZCcewGIpRDIntkM

